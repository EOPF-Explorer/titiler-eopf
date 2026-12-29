"""titiler.eopf.reader."""

from __future__ import annotations

import logging
import math
import os
import pickle
import re
import threading
import time
import warnings
from collections.abc import Callable
from functools import cached_property, lru_cache
from pathlib import Path
from typing import Any, Literal
from urllib.parse import urlparse

import attr
import numpy
import obstore
import xarray
import zarr
from affine import Affine
from morecantile import Tile, TileMatrixSet
from rasterio import windows
from rasterio.crs import CRS
from rasterio.features import bounds as featureBounds
from rasterio.transform import array_bounds, from_bounds
from rasterio.warp import calculate_default_transform, transform_bounds
from rio_tiler.constants import WEB_MERCATOR_TMS, WGS84_CRS
from rio_tiler.errors import ExpressionMixingWarning, InvalidExpression, RioTilerError
from rio_tiler.experimental.xarray import GeoArrayReader
from rio_tiler.io.base import BaseReader
from rio_tiler.models import BandStatistics, ImageData, Info, PointData
from rio_tiler.types import BBox
from rio_tiler.utils import _get_width_height, _missing_size
from zarr.storage import ObjectStore

from titiler.core.errors import BadRequestError
from titiler.xarray.io import _parse_dsl

from .cache import RedisCache
from .settings import EOPFCacheSettings

logger = logging.getLogger(__name__)

try:
    import redis

except ImportError:  # pragma: nocover
    redis = None  # type: ignore


try:
    from obstore.auth.boto3 import Boto3CredentialProvider

    HAS_BOTO3_PROVIDER = True
except ImportError:
    HAS_BOTO3_PROVIDER = False

sel_methods = Literal["nearest", "pad", "ffill", "backfill", "bfill"]

# GeoZarr V1
spatial_keys = {"spatial:shape", "spatial:transform"}


@lru_cache(maxsize=1)
def cache_settings() -> EOPFCacheSettings:
    """This function returns a cached instance of the EOPFCacheSettings object."""
    return EOPFCacheSettings()


class MissingVariables(RioTilerError):
    """Missing Variables."""


class InvalidGeoZarrStore(RioTilerError):
    """The GeoZarr store is not a Zarr group."""


# The largest difference between a STAC item datetime and the time slice of
# the store that the reader takes for it.
ITEM_TIME_TOLERANCE = numpy.timedelta64(1, "h")


def _parse_datetime(value: str) -> numpy.datetime64:
    """Cast a `sel` value for a datetime axis.

    numpy reads any digit string as a year. Up to 4 digits are a year here too, and
    18 or more are nanoseconds since the epoch (any date after March 1973). Between
    the two, the value could be a compact date or an epoch in another unit.
    """
    if re.fullmatch(r"-?\d{5,}", value):
        if len(value.removeprefix("-")) < 18:
            raise ValueError(f"Ambiguous datetime: {value}")
        return numpy.datetime64(int(value), "ns")

    # numpy warns about a timezone and then reads `Z` as UTC
    return numpy.datetime64(value.removesuffix("Z"))


def _select_item_time(da: xarray.DataArray, item_datetime: str) -> xarray.DataArray:
    """The time slice of `da` nearest to `item_datetime`.

    Uses the smallest absolute difference, not `sel(method="nearest")`:
    the `time` axis of a store that is appended to is not always sorted
    (the Sentinel-1 RTC stores are not), and `nearest` needs a sorted index.
    A slice more than `ITEM_TIME_TOLERANCE` away is an error: a read of
    another acquisition must not look like a valid result.
    """
    target = numpy.datetime64(item_datetime, "ns")
    times = da["time"].values.astype("datetime64[ns]")
    delta = numpy.abs(times - target)
    index = int(delta.argmin())
    if delta[index] > ITEM_TIME_TOLERANCE:
        raise BadRequestError(
            f"No time slice for the item datetime {item_datetime}: the nearest "
            f"is {numpy.datetime_as_string(times[index], unit='s')}."
        )
    return da.isel(time=index)


# Bound the in-process datatree memo. Unbounded caching + version-keying would
# leak one datatree per append forever; LRU evicts the stale old versions first.
DATASET_CACHE_MAXSIZE = 64

# Throttle the store-version probe: src_path -> (monotonic_timestamp, version).
_version_cache: dict[str, tuple[float, str | None]] = {}
_version_cache_lock = threading.Lock()


def _normalize_path(src_path: str) -> str:
    """Resolve a scheme-less path to a `file://` URL; leave URLs untouched."""
    if not urlparse(src_path).scheme:
        return "file://" + str(Path(src_path).resolve())
    return src_path


@lru_cache(maxsize=DATASET_CACHE_MAXSIZE)
def _get_store(src_path: str) -> Any:
    """Build (and memoize) the obstore store for a dataset path.

    Memoized so the S3/`AWS_PROFILE` branch does not rebuild the credential
    provider / store on every request (the version probe runs per render).
    """
    parsed = urlparse(src_path)
    aws_profile = os.environ.get("AWS_PROFILE")
    if aws_profile and parsed.scheme == "s3" and HAS_BOTO3_PROVIDER:
        from obstore.store import S3Store

        return S3Store(
            parsed.netloc,
            credential_provider=Boto3CredentialProvider(),
            region=os.environ.get("AWS_DEFAULT_REGION", "us-east-1"),
            endpoint=os.environ.get("AWS_ENDPOINT_URL", None),
            virtual_hosted_style_request=False,
            prefix=parsed.path.lstrip("/"),
        )

    return obstore.store.from_url(src_path)


def _store_version(src_path: str) -> str | None:
    """Token that changes when the store's consolidated metadata changes.

    HEADs the root `zarr.json` (zarr v3 consolidated metadata) and returns its
    ETag, falling back to `last_modified`. Returns None (and logs) on any
    failure so a render never fails because the probe did.
    """
    try:
        meta = obstore.head(_get_store(src_path), "zarr.json")
        if etag := meta.get("e_tag"):
            return etag
        last_modified = meta.get("last_modified")
        return last_modified.isoformat() if last_modified else None
    except Exception as exc:  # noqa: BLE001 - never fail a render on a probe error
        logger.warning(f"Cache - could not probe store version for {src_path}: {exc}")
        return None


def _store_version_cached(src_path: str) -> str | None:
    """`_store_version` throttled to one HEAD per `version_probe_ttl` per path."""
    ttl = cache_settings().version_probe_ttl
    now = time.monotonic()
    with _version_cache_lock:
        cached = _version_cache.get(src_path)
        if cached is not None and now - cached[0] < ttl:
            return cached[1]

    # HEAD outside the lock to avoid serializing requests on network I/O.
    version = _store_version(src_path)
    with _version_cache_lock:
        _version_cache[src_path] = (now, version)
    return version


def _cache_token(src_path: str) -> tuple[str | None, int | None]:
    """Derive the `(version, lru_salt)` pair that keys the datatree caches.

    Probe enabled: `(store version, None)` — an append rolls both the
    in-process and Redis keys. Probe disabled (`version_probe_ttl <= 0`):
    `(None, metadata_ttl-wide time bucket)` — plain TTL mode; the bucket
    salts only the in-process memo so it expires on the `metadata_ttl`
    cadence, matching the Redis entry's own TTL.
    """
    settings = cache_settings()
    if settings.version_probe_ttl <= 0:
        return None, int(time.monotonic() // max(settings.metadata_ttl, 1))
    return _store_version_cached(src_path), None


def _open_from_store(src_path: str) -> xarray.DataTree:
    """Open the Zarr Group (datatree) from the store (no caching)."""
    zarr_store = ObjectStore(store=_get_store(src_path), read_only=True)
    try:
        return xarray.open_datatree(
            zarr_store,
            decode_times=True,
            decode_coords="all",
            create_default_indexes=False,
            # By default xarray will try to load the consolidated metadata
            # consolidated=True,
            # See https://github.com/pydata/xarray/issues/11361
            # use_zarr_fill_value_as_mask=True,
            zarr_format=3,
            engine="zarr",
        )
    except zarr.errors.ContainsArrayError as e:
        raise InvalidGeoZarrStore(
            f"{src_path} does not appear to be a valid GeoZarr group."
        ) from e


@lru_cache(maxsize=DATASET_CACHE_MAXSIZE)
def _open_dataset_cached(
    src_path: str, version: str | None, _ttl_bucket: int | None = None, **kwargs: Any
) -> xarray.DataTree:
    """Open a datatree, cached in-process and in Redis under a version-aware key.

    `_ttl_bucket` only participates in the lru_cache key: when version probing
    is disabled it rolls over every `metadata_ttl` seconds so the in-process
    memo expires. It is process-local (monotonic-based) and must never leak
    into the Redis key, which is shared across replicas.
    """
    settings = cache_settings()
    if not (settings.enable and settings.redis and settings.redis.host):
        return _open_from_store(src_path)

    cache_key = f"{src_path}#{version}" if version else src_path
    cache_client = redis.Redis(
        connection_pool=RedisCache.get_instance(
            settings.redis.host,
            settings.redis.port,
            settings.redis.password,
            settings.redis.db,
        )
    )

    try:
        if data_bytes := cache_client.get(cache_key):
            logger.info(f"Cache - found dataset in Cache {cache_key}")
            return pickle.loads(data_bytes)
    except redis.RedisError as e:
        # A cache outage must never break dataset opening.
        logger.warning(f"Cache - failed to read dataset from Cache {cache_key}: {e}")

    dt = _open_from_store(src_path)
    try:
        logger.info(f"Cache - adding dataset in Cache {cache_key}")
        cache_client.set(cache_key, pickle.dumps(dt), ex=settings.metadata_ttl)
    except redis.RedisError as e:
        logger.warning(f"Cache - failed to write dataset to Cache {cache_key}: {e}")
    return dt


def open_dataset(src_path: str, **kwargs: Any) -> xarray.DataTree:
    """Open Xarray dataset, keyed on the store's current version token.

    An append rewrites the store's root `zarr.json`, changing its version token,
    which produces a new cache key (in-process and in Redis) and a fresh read —
    so the newest slice becomes visible without admin cache invalidation.

    Setting `version_probe_ttl=0` opts out of version probing entirely: no HEAD
    requests are made and caching degrades to plain TTL behavior — the Redis
    entry expires after `metadata_ttl` and the in-process memo is keyed on a
    `metadata_ttl`-wide time bucket so it expires on the same cadence.

    Args:
        src_path (str): dataset path.

    Returns:
        xarray.DataTree

    """
    src_path = _normalize_path(src_path)
    version, ttl_bucket = _cache_token(src_path)
    return _open_dataset_cached(src_path, version, _ttl_bucket=ttl_bucket, **kwargs)


def _clear_open_dataset_caches() -> None:
    """Clear every datatree-related memo (datatree, store, version probe)."""
    _open_dataset_cached.cache_clear()
    _get_store.cache_clear()
    with _version_cache_lock:
        _version_cache.clear()


# Preserve the public `open_dataset.cache_clear()` contract used by benchmarks.
open_dataset.cache_clear = _clear_open_dataset_caches  # type: ignore[attr-defined]


def get_multiscale_level(
    dt: xarray.DataTree,
    variable: str,
    target_res: float,
    zoom_level_strategy: Literal["AUTO", "LOWER", "UPPER"] = "AUTO",
) -> str:
    """Return the multiscale level corresponding to the desired resolution.

    Only considers levels that actually carry `variable`: EOPF's Sentinel-2
    GeoZarr layout stores 10m-native bands (b02/b03/b04/b08) at the r10m
    level only, with every other band appearing from r20m down -- picking a
    level by resolution proximity alone (ignoring which levels the requested
    variable is even in) can select a level missing it entirely, e.g. b05 at
    r10m raising a raw `KeyError` from the datatree instead of falling back
    to the next level that actually has it. The caller already guarantees at
    least one level has `variable` (see the `layout`/`StopIteration` check
    above), so this can never end up with nothing to choose from.
    """
    ms_resolutions: list[tuple[str, float]] = [
        (
            ms["asset"],
            min(abs(ms["spatial:transform"][0]), abs(ms["spatial:transform"][4])),
        )
        for ms in dt.attrs["multiscales"]["layout"]
        if variable in dt[ms["asset"]].data_vars
    ]

    # Based on aiocogeo:
    # https://github.com/geospatial-jeff/aiocogeo/blob/5a1d32c3f22c883354804168a87abb0a2ea1c328/aiocogeo/partial_reads.py#L113-L147
    percentage = {"AUTO": 50, "LOWER": 100, "UPPER": 0}.get(zoom_level_strategy, 50)

    # Iterate over zoom levels from lowest/coarsest to highest/finest. If the `target_res` is more than `percentage`
    # percent of the way from the zoom level below to the zoom level above, then upsample the zoom level below, else
    # downsample the zoom level above.
    available_resolutions = sorted(ms_resolutions, key=lambda x: x[1], reverse=True)
    if len(available_resolutions) == 1:
        return available_resolutions[0][0]

    for i in range(0, len(available_resolutions) - 1):
        _, res_current = available_resolutions[i]
        _, res_higher = available_resolutions[i + 1]
        threshold = res_higher - (res_higher - res_current) * (percentage / 100.0)
        if target_res > threshold or target_res == res_current:
            return available_resolutions[i][0]

    # Default level is the first ms level
    return ms_resolutions[0][0]


def _arrange_dims(da: xarray.DataArray) -> xarray.DataArray:
    """Arrange coordinates and time dimensions."""
    if "x" not in da.dims and "y" not in da.dims:
        dims = da.attrs.get("spatial:dimensions")
        y_dims = ["lat", "latitude", "LAT", "LATITUDE", "Lat", "rows"]
        x_dims = ["lon", "longitude", "LON", "LONGITUDE", "Lon", "columns"]
        if dims and len(dims) == 2:
            y_dims = [dims[0]] + y_dims
            x_dims = [dims[1]] + x_dims

        try:
            latitude_var_name = next(name for name in y_dims if name in da.dims)
            longitude_var_name = next(name for name in x_dims if name in da.dims)
        except StopIteration as e:
            raise ValueError(f"Couldn't find X/Y dimensions in {da.name}") from e

        da = da.rename({latitude_var_name: "y", longitude_var_name: "x"})

    if "TIME" in da.dims:
        da = da.rename({"TIME": "time"})

    if extra_dims := [d for d in da.dims if d not in ["x", "y"]]:
        da = da.transpose(*extra_dims, "y", "x")
    else:
        da = da.transpose("y", "x")

    # If min/max values are stored in `valid_range` we add them in `valid_min/valid_max`
    vmin, vmax = da.attrs.get("valid_min"), da.attrs.get("valid_max")
    if "valid_range" in da.attrs and not (vmin is not None and vmax is not None):
        valid_range = da.attrs["valid_range"]
        da.attrs.update({"valid_min": valid_range[0], "valid_max": valid_range[1]})

    return da


def _has_multiscales(conventions: list[dict]) -> bool:
    return next(
        (
            True
            for c in conventions
            if c["uuid"] == "d35379db-88df-4056-af3a-620245f8e347"
        ),
        False,
    )


def _has_spatial(conventions: list[dict]) -> bool:
    return next(
        (
            True
            for c in conventions
            if c["uuid"] == "689b58e2-cf7b-45e0-9fff-9cfc0883d6b4"
        ),
        False,
    )


def _write_spatial(conventions: list[dict]) -> list[dict]:
    if not _has_spatial(conventions):
        conventions.append(
            {
                "schema_url": "https://raw.githubusercontent.com/zarr-conventions/spatial/refs/tags/v1/schema.json",
                "spec_url": "https://github.com/zarr-conventions/spatial/blob/v1/README.md",
                "uuid": "689b58e2-cf7b-45e0-9fff-9cfc0883d6b4",
                "name": "spatial:",
                "description": "Spatial coordinate information",
            }
        )
    return conventions


def _has_proj(conventions: list[dict]) -> bool:
    return next(
        (
            True
            for c in conventions
            if c["uuid"] == "f17cb550-5864-4468-aeb7-f3180cfb622f"
        ),
        False,
    )


def _write_proj(conventions: list[dict]) -> list[dict]:
    if not _has_proj(conventions):
        conventions.append(
            {
                "uuid": "f17cb550-5864-4468-aeb7-f3180cfb622f",
                "schema_url": "https://raw.githubusercontent.com/zarr-experimental/geo-proj/refs/tags/v1/schema.json",
                "spec_url": "https://github.com/zarr-experimental/geo-proj/blob/v1/README.md",
                "name": "proj:",
                "description": "Coordinate reference system information for geospatial data",
            }
        )
    return conventions


def _get_proj_crs(attributes: dict) -> CRS:
    """Get CRS defined by PROJ conventions."""
    proj_string = next(
        (  # type: ignore
            attributes.get(key)
            for key in ["proj:code", "proj:wkt2", "proj:projjson"]
            if key in attributes
        )
    )
    return CRS.from_user_input(proj_string)


def buffer_grid(
    bbox: BBox, width: int, height: int, buffer: float
) -> tuple[BBox, int, int]:
    """Expand an output grid by ``buffer`` pixels on each side.

    The same rule as rio-tiler: ``buffer`` is a multiple of 0.5, and the
    output grows by ``2 * buffer`` pixels (0.5 -> 257 x 257, 1 -> 258 x 258
    for 256 x 256). The pixel size does not change. ``bbox`` is in the
    output CRS.

    `GeoZarrReader.part` and the openEO angle bands both use this function,
    so that all the bands of one read have the same grid.
    """
    extra = round(2 * buffer)
    pad_x = extra / 2 * (bbox[2] - bbox[0]) / width
    pad_y = extra / 2 * (bbox[3] - bbox[1]) / height
    return (
        (bbox[0] - pad_x, bbox[1] - pad_y, bbox[2] + pad_x, bbox[3] + pad_y),
        width + extra,
        height + extra,
    )


def _apply_buffer(
    bbox: BBox,
    bounds_crs: CRS,
    bounds_in_dst_crs: BBox,
    dst_crs: CRS,
    width: int | None,
    height: int | None,
    buffer: float | None,
) -> tuple[BBox, CRS, BBox, int | None, int | None]:
    """The read grid of `GeoZarrReader.part`, with ``buffer`` applied.

    Returns ``(bbox, bounds_crs, bounds_in_dst_crs, width, height)``. With a
    buffer, ``bbox`` becomes the buffered bounds in ``dst_crs``. A buffer
    needs ``width`` and ``height``: without them it is ignored, with a
    warning.
    """
    if not buffer:
        return bbox, bounds_crs, bounds_in_dst_crs, width, height
    if width is None or height is None:
        warnings.warn(
            "`buffer` needs `width` and `height`; it is ignored.",
            UserWarning,
            stacklevel=3,
        )
        return bbox, bounds_crs, bounds_in_dst_crs, width, height
    buffered, width, height = buffer_grid(bounds_in_dst_crs, width, height, buffer)
    return buffered, dst_crs, buffered, width, height


def get_target_resolution(
    *,
    input_crs: CRS,
    output_crs: CRS,
    input_bounds: BBox,
    input_height: int,
    input_width: int,
    input_transform: Affine,
    output_bounds: BBox | None = None,
    output_max_size: int | None = None,
    output_height: int | None = None,
    output_width: int | None = None,
) -> float:
    """Get Target Resolution."""
    # Get Target expected resolution in Dataset CRS
    # 1. Reprojection
    if output_crs and output_crs != input_crs:
        dst_transform = calculate_output_transform(
            input_crs,
            input_bounds,
            input_height,
            input_width,
            output_crs,
            # bounds is supposed to be in output_crs
            out_bounds=output_bounds,
            out_max_size=output_max_size,
            out_height=output_height,
            out_width=output_width,
        )
        return dst_transform.a

    # 2. No Reprojection
    # If no bounds we assume the full dataset bounds
    bounds = output_bounds or input_bounds
    window = windows.from_bounds(*bounds, transform=input_transform)
    if output_max_size:
        output_height, output_width = _get_width_height(
            output_max_size, round(window.height), round(window.width)
        )

    elif _missing_size(output_width, output_height):
        ratio = window.height / window.width
        if output_width:
            output_height = math.ceil(output_width * ratio)
        else:
            output_width = math.ceil(output_height / ratio)

    height = output_height or max(1, round(window.height))
    width = output_width or max(1, round(window.width))
    return from_bounds(*bounds, height=height, width=width).a


def _get_zoom(
    tms: TileMatrixSet,
    crs: CRS,
    width: int,
    height: int,
    bounds: BBox,
) -> int:
    """Get MaxZoom for a Group."""
    tms_crs = tms.rasterio_crs
    if crs != tms_crs:
        transform, _, _ = calculate_default_transform(
            crs,
            tms_crs,
            width,
            height,
            *bounds,
        )
    else:
        transform = from_bounds(*bounds, width, height)

    resolution = max(abs(transform[0]), abs(transform[4]))
    return tms.zoom_for_res(resolution)


@attr.s
class GeoZarrReader(BaseReader):
    """Zarr dataset Reader.

    Attributes:
        input (str): dataset path.
        datatree (xarray.DataTree): Xarray datatree.
        tms (morecantile.TileMatrixSet): TileMatrixSet grid definition. Defaults to `WebMercatorQuad`.
        opener (Callable): Xarray datatree opener. Defaults to `open_dataset`.
        opener_options (dict): Options to forward to the opener callable.

    Examples:
        >>> with GeoZarrReader("geo-zarr-v1",) as src:
                print(src)

    """

    input: str = attr.ib()
    datatree: xarray.DataTree = attr.ib(default=None)

    tms: TileMatrixSet = attr.ib(default=WEB_MERCATOR_TMS)
    minzoom: int = attr.ib(default=None)
    maxzoom: int = attr.ib(default=None)

    opener: Callable[..., xarray.DataTree] = attr.ib(default=open_dataset)
    opener_options: dict = attr.ib(factory=dict)

    # The datetime of the STAC item that points to this store. A store can
    # stack several acquisitions on a `time` dimension (e.g. Sentinel-1 RTC),
    # with one item per acquisition: read the item's own time slice.
    item_datetime: str | None = attr.ib(default=None)

    groups: list[str] = attr.ib(init=False)
    variables: list[str] = attr.ib(init=False)

    def __attrs_post_init__(self) -> None:
        """Set bounds and CRS."""
        if not self.datatree:
            self.datatree = self.opener(self.input, **self.opener_options)

        self.groups = self._get_groups()
        self.variables = self._get_variables()

        attributes = self.datatree.attrs
        conventions: list[dict] = attributes.get("zarr_conventions", [])

        bounds: BBox | None = None
        crs: CRS | None = None

        # bbox and crs
        if _has_spatial(conventions) and _has_proj(conventions):
            bounds = attributes.get("spatial:bbox")
            crs = _get_proj_crs(attributes)

            try:
                # Get Max Zoom for the root group
                self.maxzoom = self.get_maxzoom("/")

                # Get Min Zoom for the root group
                self.minzoom = self.get_minzoom("/")
            except AssertionError:
                pass

        if all([bounds, crs]):
            self.bounds = bounds
            self.crs = crs
        else:
            # There might not be global bounds/CRS for a Zarr Store
            # ref: https://github.com/EOPF-Explorer/data-model/issues/156
            self.crs = WGS84_CRS
            minx, miny, maxx, maxy = zip(
                *[self.get_bounds(group, self.crs) for group in self.groups]
            )
            self.bounds = (min(minx), min(miny), max(maxx), max(maxy))

        self.minzoom = self.minzoom if self.minzoom is not None else self.tms.minzoom
        self.maxzoom = self.maxzoom if self.maxzoom is not None else self.tms.maxzoom

    def _get_groups(self) -> list[str]:  # noqa: C901
        """return GeoZARR groups within the datatree."""
        groups: list[str] = []
        ms_groups: list[str] = []

        for g in self.datatree.groups:
            # GeoZarr V1
            if conventions := self.datatree[g].attrs.get("zarr_conventions"):
                # NOTE: should we also check for `statial:` and `proj:` attributes?
                is_geozarr = _has_spatial(conventions) and _has_proj(conventions)
                if _has_multiscales(conventions):
                    ms_groups.append(g)
                    # NOTE: Only support Multiscale groups with spatial/proj
                    if is_geozarr:
                        # validate spatial/proj?
                        groups.append(g)

                else:
                    # NOTE: We skip if group is within a multiscale
                    if any(g.startswith(msg) for msg in ms_groups):
                        continue

                    elif self.datatree[g].data_vars:
                        # NOTE: Only support groups with spatial/proj
                        if is_geozarr:
                            # validate spatial/proj?
                            groups.append(g)

            # TODO: Check if the group has geozarr Arrays
            else:
                # We skip if group is within a multiscale
                if any(g.startswith(msg) for msg in ms_groups):
                    continue

                # Array within group without conventions
                elif self.datatree[g].data_vars:
                    for _, data_array in self.datatree[g].data_vars.items():
                        if conventions := data_array.attrs.get("zarr_conventions"):
                            if _has_spatial(conventions) and _has_proj(conventions):
                                groups.append(g)
                                break

        return groups

    def _get_variables(self) -> list[str]:
        """Return available variables for a group."""
        variables: list[str] = []

        for g in self.groups:
            # Select a group
            tree = self.datatree[g]

            # We don't add `/` for root level variables
            group_name = f"{g}:" if g != "/" else ""

            # If a Group is a Multiscale group then we collect variables from all scales
            # GeoZarr V1
            if _has_multiscales(tree.attrs.get("zarr_conventions", [])):
                all_vars = set()
                for ms_group in tree.groups:
                    all_vars.update(
                        {
                            var
                            for var, data_array in self.datatree[
                                ms_group
                            ].data_vars.items()
                            if data_array.ndim > 0
                        }
                    )
                variables.extend(f"{group_name}{v}" for v in sorted(all_vars))

            else:
                # Only include multidimensional data variables (not 0D attributes)
                multidim_vars = [
                    var
                    for var, data_array in tree.data_vars.items()
                    if data_array.ndim > 0
                ]
                variables.extend(f"{group_name}{v}" for v in multidim_vars)

        return variables

    def get_bounds(self, group: str, crs: CRS = WGS84_CRS) -> BBox:  # noqa: C901
        """Get BBox for a Group."""
        tree = self.datatree[group]
        conventions = tree.attrs.get("zarr_conventions", [])

        bbox: list[float] | None
        bounds_crs: CRS | None

        # GeoZarr V1
        if _has_proj(conventions) and _has_spatial(conventions):
            bounds_crs = _get_proj_crs(tree.attrs)

            # NOTE: Not on spec but titiler-eopf makes bbox mandatory for GeoZarr V1
            bbox = tree.attrs.get("spatial:bbox")

        # Not GeoZarr
        else:
            raise ValueError(
                f"Group {group} does not have spatial attributes or multiscales."
            )

        assert (
            bounds_crs is not None and bbox is not None
        ), f"Counldn't determine bounds and CRS for group {group}"

        return transform_bounds(bounds_crs, crs, *bbox, densify_pts=21)  # type: ignore

    # TODO: add cache
    def get_minzoom(self, group: str) -> int:  # noqa: C901
        """Get MinZoom for a Group."""
        tree = self.datatree[group]
        conventions = tree.attrs.get("zarr_conventions", [])

        # NOTE: If not multiscale we return `maxzoom`
        # GeoZarr V1
        if (
            _has_multiscales(conventions)
            and _has_proj(conventions)
            and _has_spatial(conventions)
        ):
            crs = _get_proj_crs(tree.attrs)

            # NOTE: Layout should be ordered from highest/finest to lowest/coarsest resolution, so we select the last one
            layout = tree.attrs["multiscales"]["layout"][-1]

            # NOTE: Not on spec but titiler-eopf makes transform/shape mandatory for GeoZarr V1
            transform: Affine | None = None
            height: int | None = None
            width: int | None = None
            # Get transform/shape from layout object or fallback to group attributes
            if (shape := layout.get("spatial:shape")) and (
                tr := layout.get("spatial:transform")
            ):
                transform = Affine(*tr)
                height, width = shape
            else:
                ms_attrs = tree[layout["asset"]].attrs
                if (shape := ms_attrs.get("spatial:shape")) and (
                    tr := ms_attrs.get("spatial:transform")
                ):
                    transform = Affine(*tr)
                    height, width = shape

            assert (
                transform and height and width
            ), f"Couldn't determine transform and shape for group {group}"

            bbox = list(array_bounds(height, width, transform))
            return _get_zoom(
                self.tms,
                crs,
                width,
                height,
                bbox,
            )

        return self.get_maxzoom(group)

    # TODO: add cache
    def get_maxzoom(self, group: str) -> int:  # noqa: C901
        """Get MaxZoom for a Group."""
        tree = self.datatree[group]
        conventions = tree.attrs.get("zarr_conventions", [])

        # GeoZarr V1
        if _has_proj(conventions) and _has_spatial(conventions):
            crs = _get_proj_crs(tree.attrs)

            # NOTE: Not on spec but titiler-eopf makes transform/shape mandatory for GeoZarr V1
            transform: Affine | None = None
            height: int | None = None
            width: int | None = None

            if _has_multiscales(conventions):
                # NOTE: Layout should be ordered from highest/finest to lowest/coarsest resolution, so we select the first one
                layout = tree.attrs["multiscales"]["layout"][0]

                # Get transform/shape from layout object or fallback to group attributes
                if (shape := layout.get("spatial:shape")) and (
                    tr := layout.get("spatial:transform")
                ):
                    transform = Affine(*tr)
                    height, width = shape
                else:
                    ms_attrs = tree[layout["asset"]].attrs
                    if (shape := ms_attrs.get("spatial:shape")) and (
                        tr := ms_attrs.get("spatial:transform")
                    ):
                        transform = Affine(*tr)
                        height, width = shape

            elif (shape := tree.attrs.get("spatial:shape")) and (
                tr := tree.attrs.get("spatial:transform")
            ):
                transform = Affine(*tr)
                height, width = shape

            assert (
                transform and height and width
            ), f"Couldn't determine transform and shape for group {group}"

            bbox = list(array_bounds(height, width, transform))
            return _get_zoom(
                self.tms,
                crs,
                width,
                height,
                bbox,
            )

        else:
            raise ValueError(
                f"Group {group} does not have spatial attributes or multiscales, can't determine maxzoom."
            )

    def _get_variable(  # noqa: C901
        self,
        group: str,
        variable: str,
        *,
        sel: list[str] | None = None,
        # MultiScale Selection
        bounds: BBox | None = None,
        height: int | None = None,
        width: int | None = None,
        max_size: int | None = None,
        dst_crs: CRS | None = None,
    ) -> xarray.DataArray:
        """Get DataArray from xarray Dataset."""
        if max_size and (width or height):
            warnings.warn(
                "'max_size' will be ignored with with 'height' and 'width' set.",
                UserWarning,
                stacklevel=2,
            )
            max_size = None

        tree = self.datatree[group]
        conventions = tree.attrs.get("zarr_conventions", [])

        dataset_crs: CRS | None = None
        dataset_bbox: list[float] | None = None
        dataset_transform: list[float] | Affine | None = None
        dataset_shape: list[int] | None = None
        spatial_dims: list[str] | None = None
        layout_height: int
        layout_width: int

        # GeoZarr V1
        if _has_multiscales(conventions):
            logger.info("Multiscale - Selection using GeoZarr V1 (Conventions)")

            # NOTE: Should EOPF GeoZarr enforce spatial/proj conventions for multiscale groups?
            # if not _has_proj(conventions) and not _has_spatial(conventions):
            #     raise ValueError(f"Multiscale group {group} should have spatial and proj conventions.")

            # 1. Get Spatial/Proj info from the multiscale group
            if _has_proj(conventions):
                dataset_crs = _get_proj_crs(tree.attrs)

            if _has_spatial(conventions):
                spatial_dims = tree.attrs["spatial:dimensions"]
                dataset_bbox = tree.attrs.get("spatial:bbox")
                dataset_transform = tree.attrs.get("spatial:transform")

            # NOTE: Default asset (where variable is present)
            # This assume, the Multiscale are ordered from higher resolution To lower resolution
            try:
                layout = next(
                    (
                        mt
                        for mt in tree.attrs["multiscales"]["layout"]
                        if variable in tree[mt["asset"]].data_vars
                    )
                )
            except StopIteration as e:
                raise MissingVariables(
                    f"Variable '{variable}' not found in any multiscale level of group '{group}'"
                ) from e

            scale = layout["asset"]  # Default asset from first layout

            # 2. Check the first layout for spatial/proj info
            dataset_bbox = dataset_bbox or layout.get("spatial:bbox")
            dataset_transform = dataset_transform or layout.get("spatial:transform")
            dataset_shape = tree[scale].attrs.get("spatial:shape")

            # 3. Check Zarr conventions from the Zarr Array
            layout_conventions = tree[scale].attrs.get("zarr_conventions", [])
            # Get Spatial/Proj info from the Array
            if _has_proj(layout_conventions):
                dataset_crs = _get_proj_crs(tree[scale].attrs)

            if _has_spatial(layout_conventions):
                spatial_dims = tree[scale].attrs["spatial:dimensions"]
                dataset_bbox = tree[scale].attrs.get("spatial:bbox", dataset_bbox)
                dataset_transform = tree[scale].attrs.get(
                    "spatial:transform", dataset_transform
                )
                dataset_shape = tree[scale].attrs.get("spatial:shape", dataset_shape)

            assert (
                spatial_dims
            ), f"Group {group} and/or multiscale do not have spatial conventions set."

            if not dataset_shape:
                if len(spatial_dims) > 2:
                    spatial_dims = spatial_dims[:2]

                ydim = spatial_dims[0]
                xdim = spatial_dims[1]
                shape = tree[scale][variable].shape
                dims = list(tree[scale][variable].dims)
                dataset_shape = [shape[dims.index(ydim)], shape[dims.index(xdim)]]

            layout_height, layout_width = dataset_shape

            # NOTE: none of those required attributes are in the current specification
            assert dataset_bbox, f"Couldn't determine dataset bounds for group {group} and variable {variable}"
            assert dataset_crs, f"Couldn't determine dataset CRS for group {group} and variable {variable}"
            assert dataset_transform, f"Couldn't determine dataset transform for group {group} and variable {variable}"

            # NOTE: Select a Multiscale Layer based on output resolution
            if any([bounds, height, width, max_size]):
                target_res = get_target_resolution(
                    input_crs=dataset_crs,
                    output_crs=dst_crs,
                    input_bounds=(
                        dataset_bbox[0],
                        dataset_bbox[1],
                        dataset_bbox[2],
                        dataset_bbox[3],
                    ),
                    input_height=layout_height,
                    input_width=layout_width,
                    input_transform=Affine(*dataset_transform),  # type: ignore
                    output_bounds=bounds,
                    output_max_size=max_size,
                    output_height=height,
                    output_width=width,
                )

                scale = get_multiscale_level(tree, variable, target_res)  # type: ignore

                layout = next(
                    filter(
                        lambda x: x["asset"] == scale,
                        tree.attrs["multiscales"]["layout"],
                    )
                )
                dataset_transform = tree[scale].attrs.get(
                    "spatial:transform", layout["spatial:transform"]
                )

            # Select the multiscale group and variable
            da = tree[scale][variable]
            if not da.attrs.get("zarr_conventions"):
                da.attrs["zarr_conventions"] = []

            _write_spatial(da.attrs["zarr_conventions"])
            _write_proj(da.attrs["zarr_conventions"])
            # Forward proj attributes from the level group (or the multiscale group)
            proj_attrs = (
                tree[scale].attrs
                if _has_proj(tree[scale].attrs.get("zarr_conventions", []))
                else tree.attrs
            )
            for key in ["proj:code", "proj:wkt2", "proj:projjson"]:
                if key not in da.attrs and key in proj_attrs:
                    da.attrs[key] = proj_attrs[key]

            da.attrs["spatial:dimensions"] = spatial_dims
            if dataset_transform:
                da.attrs["spatial:transform"] = dataset_transform

            logger.info(
                f"Multiscale - selecting group {group} with scale {scale} and variable {variable}"
            )

        # No Multiscale but group as spatial/proj conventions
        elif _has_proj(conventions) and _has_spatial(conventions):
            logger.info("No Multiscale")

            da = tree[variable]

            # Forward conventions from group to array
            if not da.attrs.get("zarr_conventions"):
                da.attrs["zarr_conventions"] = []

            _write_spatial(da.attrs["zarr_conventions"])
            _write_proj(da.attrs["zarr_conventions"])

            for key in ["proj:code", "proj:wkt2", "proj:projjson"]:
                if key not in da.attrs and key in tree.attrs:
                    da.attrs[key] = tree.attrs[key]

            da.attrs["spatial:dimensions"] = da.attrs.get(
                "spatial:dimensions", tree.attrs["spatial:dimensions"]
            )
            if tr := tree.attrs.get("spatial:transform"):
                da.attrs["spatial:transform"] = da.attrs.get("spatial:transform", tr)

        # No Multiscale and no spatial/proj conventions at group level
        else:
            logger.info("No Multiscale")

            # Select Variable (xarray.DataArray)
            da = tree[variable]

        conventions = tree.attrs.get("zarr_conventions", [])
        if not _has_proj(conventions) and _has_spatial(conventions):
            raise ValueError(
                f"Group {group} or Array {variable} do not have spatial/geo-proj conventions."
            )

        selectors = _parse_dsl(sel)
        if (
            self.item_datetime
            and "time" in da.dims
            and not any(s["dimension"] == "time" for s in selectors)
        ):
            da = _select_item_time(da, self.item_datetime)

        for selector in selectors:
            dimension = selector["dimension"]
            values = selector["values"]
            method = selector["method"]

            # TODO: add more casting
            # cast string to dtype of the dimension
            if da[dimension].dtype != "O":
                try:
                    if da[dimension].dtype.kind == "M":
                        values = [_parse_datetime(v) for v in values]
                    else:
                        values = [da[dimension].dtype.type(v) for v in values]
                except (ValueError, TypeError, OverflowError) as exc:
                    # e.g. a datetime `sel` against a stale int64 axis:
                    # degrade to 4xx instead of escaping as a 500.
                    raise BadRequestError(
                        f"Cannot select {dimension}={values!r} on a "
                        f"{da[dimension].dtype} axis"
                    ) from exc

            da = da.sel(
                {dimension: values[0] if len(values) < 2 else values},
                method=method,
            )

        da = _arrange_dims(da)
        assert len(da.dims) in [
            2,
            3,
        ], "rio_tiler.io.xarray.DatasetReader can only work with 2D or 3D DataArray"

        return da

    @cached_property
    def _variable_idx(self) -> dict[str, str]:
        return {v: f"var{ix}" for ix, v in enumerate(self.variables)}

    def parse_expression(self, expression: str) -> list[str]:
        """Parse rio-tiler band math expression."""
        if "eval" in expression:
            raise InvalidExpression("Invalid expression")

        input_assets = "|".join(re.escape(key) for key in self.variables)
        _re = re.compile(rf"(?<!\w)({input_assets})(?!\w)")
        variables = list(set(re.findall(_re, expression)))
        if not variables:
            raise InvalidExpression(
                f"Could not find any valid variables in '{expression}' expression"
            )

        return variables

    def _convert_expression_to_index(self, expression: str) -> str:
        input_assets = "|".join(re.escape(key) for key in self.variables)
        _re = re.compile(rf"(?<!\w)({input_assets})(?!\w)")
        return _re.sub(lambda x: self._variable_idx[x.group()], expression)

    def _convert_expression_from_index(self, expression: str) -> str:
        input_assets = "|".join(re.escape(key) for key in self._variable_idx.values())
        _re = re.compile(rf"(?<!\w)({input_assets})(?!\w)")
        _variable_idx = {v: k for k, v in self._variable_idx.items()}
        return _re.sub(lambda x: _variable_idx[x.group()], expression)

    def info(  # type: ignore
        self,
        *,
        variables: list[str] | None = None,
        sel: list[str] | None = None,
    ) -> dict[str, Info]:
        """Return xarray.DataArray info.

        Variables that fail to load will be skipped and logged as warnings.
        """
        variables = variables or self.variables

        def _get_info_safe(group_var: str) -> Info | None:
            """Get info for a single variable, with error handling."""
            try:
                group, variable = (
                    group_var.split(":") if ":" in group_var else ("/", group_var)
                )
                with GeoArrayReader(
                    input=self._get_variable(group, variable, sel=sel),
                    options={},
                ) as da:
                    info_dict = da.info().model_dump()
                    return Info(
                        **info_dict,
                        group=group,
                        variable=variable,
                    )
            except Exception as e:
                logger.info(f"Failed to get info for variable '{group_var}': {e!s}")
                return None

        # Build result dictionary, skipping variables that failed
        result = {}
        for gv in variables:
            info_data = _get_info_safe(gv)
            if info_data is not None:
                result[gv] = info_data
        return result

    def statistics(  # type: ignore
        self,
        *args: Any,
        variables: list[str] | None = None,
        expression: str | None = None,
        sel: list[str] | None = None,
        **kwargs: Any,
    ) -> dict[str, dict[str, BandStatistics]]:
        """Return statistics from a dataset."""
        raise NotImplementedError

    def tile(  # type: ignore
        self,
        tile_x: int,
        tile_y: int,
        tile_z: int,
        *args: Any,
        variables: list[str] | None = None,
        expression: str | None = None,
        tilesize: int | None = None,
        sel: list[str] | None = None,
        **kwargs: Any,
    ) -> ImageData:
        """Read a Web Map tile from a dataset."""
        tile_bounds = tuple(self.tms.xy_bounds(Tile(x=tile_x, y=tile_y, z=tile_z)))
        dst_crs = self.tms.rasterio_crs

        img_stack: list[ImageData] = []

        if variables and expression:
            warnings.warn(
                "Both expression and assets passed; expression will overwrite assets parameter.",
                ExpressionMixingWarning,
                stacklevel=2,
            )

        if expression:
            variables = self.parse_expression(expression)

        if not variables:
            raise MissingVariables(
                "`variables` must be passed via `expression` or `variables` options."
            )

        matrix = self.tms.matrix(tile_z)

        for gv in variables:
            group, variable = gv.split(":") if ":" in gv else ("/", gv)
            with GeoArrayReader(
                input=self._get_variable(
                    group,
                    variable,
                    sel=sel,
                    bounds=(
                        tile_bounds[0],
                        tile_bounds[1],
                        tile_bounds[2],
                        tile_bounds[3],
                    ),
                    height=tilesize or matrix.tileHeight,
                    width=tilesize or matrix.tileWidth,
                    dst_crs=dst_crs,
                ),
                tms=self.tms,
                options={},
            ) as da:
                img = da.tile(
                    tile_x,
                    tile_y,
                    tile_z,
                    *args,
                    tilesize=tilesize,
                    **kwargs,
                )
                if expression:
                    if len(img.band_names) > 1:
                        raise InvalidExpression(
                            "Can't use `expression` for multidim dataset: the variable has "
                            f"{len(img.band_names)} bands. Select a single slice with `sel=` "
                            "(e.g. `sel=time=...`)."
                        )
                    # NOTE: create band_names in form of Var{ix} used later for expressions
                    img.band_names = [self._variable_idx[gv]]

                if len(img.band_names) > 1 or sel:
                    img.band_descriptions = [f"{gv}|{b}" for b in img.band_descriptions]
                else:
                    img.band_descriptions = [gv]

                img_stack.append(img)

        img = ImageData.create_from_list(img_stack)

        if expression:
            # NOTE: translate expression from {group:variable} to Var{ix}
            expression = self._convert_expression_to_index(expression)

            # NOTE: `apply_expression` method uses band_names (e.g b1) not band_descriptions
            img = img.apply_expression(expression)

            # NOTE: transform expression back
            img.band_descriptions = [
                self._convert_expression_from_index(b) for b in img.band_descriptions
            ]

        img.band_names = [f"b{ix + 1}" for ix in range(img.count)]
        img.assets = [self.input]

        return img

    def part(
        self,
        bbox: BBox,
        dst_crs: CRS | None = None,
        bounds_crs: CRS = WGS84_CRS,
        variables: list[str] | None = None,
        expression: str | None = None,
        max_size: int | None = None,
        height: int | None = None,
        width: int | None = None,
        sel: list[str] | None = None,
        **kwargs: Any,
    ) -> ImageData:
        """Read part of a dataset.

        ``buffer`` (in ``kwargs``): pixels added on each side of the output,
        as in rio-tiler (e.g. openEO `load_collection`'s `tile_buffer`).
        `GeoArrayReader.part` does not apply it, so it is applied here. It
        needs ``width`` and ``height``.
        """
        dst_crs = dst_crs or bounds_crs

        bounds_in_dst_crs = (
            transform_bounds(bounds_crs, dst_crs, *bbox, densify_pts=21)
            if dst_crs != bounds_crs
            else bbox
        )

        bbox, bounds_crs, bounds_in_dst_crs, width, height = _apply_buffer(
            bbox,
            bounds_crs,
            bounds_in_dst_crs,
            dst_crs,
            width,
            height,
            kwargs.pop("buffer", None),
        )

        img_stack: list[ImageData] = []

        if variables and expression:
            warnings.warn(
                "Both expression and assets passed; expression will overwrite assets parameter.",
                ExpressionMixingWarning,
                stacklevel=2,
            )

        if expression:
            variables = self.parse_expression(expression)

        if not variables:
            raise MissingVariables(
                "`variables` must be passed via `expression` or `variables` options."
            )

        for gv in variables:
            group, variable = gv.split(":") if ":" in gv else ("/", gv)
            with GeoArrayReader(
                input=self._get_variable(
                    group,
                    variable,
                    sel=sel,
                    bounds=bounds_in_dst_crs,
                    height=height,
                    width=width,
                    max_size=max_size,
                    dst_crs=dst_crs,
                ),
                tms=self.tms,
                options={},
            ) as da:
                img = da.part(
                    bbox,
                    dst_crs=dst_crs,
                    bounds_crs=bounds_crs,
                    max_size=max_size,
                    height=height,
                    width=width,
                    **kwargs,
                )
                if expression:
                    if len(img.band_names) > 1:
                        raise InvalidExpression(
                            "Can't use `expression` for multidim dataset: the variable has "
                            f"{len(img.band_names)} bands. Select a single slice with `sel=` "
                            "(e.g. `sel=time=...`)."
                        )
                    # NOTE: create band_names in form of Var{ix} used later for expressions
                    img.band_names = [self._variable_idx[gv]]

                if len(img.band_names) > 1 or sel:
                    img.band_descriptions = [f"{gv}|{b}" for b in img.band_descriptions]
                else:
                    img.band_descriptions = [gv]

                img_stack.append(img)

        img = ImageData.create_from_list(img_stack)

        if expression:
            # NOTE: translate expression from {group:variable} to Var{ix}
            expression = self._convert_expression_to_index(expression)

            # NOTE: `apply_expression` method uses band_names (e.g b1) not band_descriptions
            img = img.apply_expression(expression)

            # NOTE: transform expression back
            img.band_descriptions = [
                self._convert_expression_from_index(b) for b in img.band_descriptions
            ]

        img.band_names = [f"b{ix + 1}" for ix in range(img.count)]
        img.assets = [self.input]

        return img

    def preview(
        self,
        *args: Any,
        variables: list[str] | None = None,
        expression: str | None = None,
        max_size: int | None = 1024,
        height: int | None = None,
        width: int | None = None,
        sel: list[str] | None = None,
        dst_crs: CRS | None = None,
        **kwargs: Any,
    ) -> ImageData:
        """Return a preview of a dataset."""
        img_stack: list[ImageData] = []

        if variables and expression:
            warnings.warn(
                "Both expression and assets passed; expression will overwrite assets parameter.",
                ExpressionMixingWarning,
                stacklevel=2,
            )

        if expression:
            variables = self.parse_expression(expression)

        if not variables:
            raise MissingVariables(
                "`variables` must be passed via `expression` or `variables` options."
            )

        for gv in variables:
            group, variable = gv.split(":") if ":" in gv else ("/", gv)
            with GeoArrayReader(
                input=self._get_variable(
                    group,
                    variable,
                    sel=sel,
                    height=height,
                    width=width,
                    max_size=max_size,
                    dst_crs=dst_crs,
                ),
                tms=self.tms,
                options={},
            ) as da:
                img = da.preview(
                    *args,
                    max_size=max_size,
                    height=height,
                    width=width,
                    dst_crs=dst_crs,
                    **kwargs,
                )
                if expression:
                    if len(img.band_names) > 1:
                        raise InvalidExpression(
                            "Can't use `expression` for multidim dataset: the variable has "
                            f"{len(img.band_names)} bands. Select a single slice with `sel=` "
                            "(e.g. `sel=time=...`)."
                        )
                    # NOTE: create band_names in form of Var{ix} used later for expressions
                    img.band_names = [self._variable_idx[gv]]

                if len(img.band_names) > 1 or sel:
                    img.band_descriptions = [f"{gv}|{b}" for b in img.band_descriptions]
                else:
                    img.band_descriptions = [gv]

                img_stack.append(img)

        img = ImageData.create_from_list(img_stack)

        if expression:
            # NOTE: translate expression from {group:variable} to Var{ix}
            expression = self._convert_expression_to_index(expression)

            # NOTE: `apply_expression` method uses band_names (e.g b1) not band_descriptions
            img = img.apply_expression(expression)

            # NOTE: transform expression back
            img.band_descriptions = [
                self._convert_expression_from_index(b) for b in img.band_descriptions
            ]

        img.band_names = [f"b{ix + 1}" for ix in range(img.count)]
        img.assets = [self.input]

        return img

    def point(  # type: ignore
        self,
        *args: Any,
        variables: list[str] | None = None,
        expression: str | None = None,
        sel: list[str] | None = None,
        **kwargs: Any,
    ) -> PointData:
        """Read a pixel value from a dataset."""
        pts_stack: list[PointData] = []

        if variables and expression:
            warnings.warn(
                "Both expression and assets passed; expression will overwrite assets parameter.",
                ExpressionMixingWarning,
                stacklevel=2,
            )

        if expression:
            variables = self.parse_expression(expression)

        if not variables:
            raise MissingVariables(
                "`variables` must be passed via `expression` or `variables` options."
            )

        for gv in variables:
            group, variable = gv.split(":") if ":" in gv else ("/", gv)
            with GeoArrayReader(
                input=self._get_variable(group, variable, sel=sel),
                tms=self.tms,
                options={},
            ) as da:
                pt = da.point(*args, **kwargs)
                if expression:
                    if len(pt.band_names) > 1:
                        raise InvalidExpression(
                            "Can't use `expression` for multidim dataset: the variable has "
                            f"{len(pt.band_names)} bands. Select a single slice with `sel=` "
                            "(e.g. `sel=time=...`)."
                        )
                    # NOTE: create band_names in form of Var{ix} used later for expressions
                    pt.band_names = [self._variable_idx[gv]]

                if len(pt.band_names) > 1 or sel:
                    pt.band_descriptions = [f"{gv}|{b}" for b in pt.band_descriptions]
                else:
                    pt.band_descriptions = [gv]

                pts_stack.append(pt)

        pt = PointData.create_from_list(pts_stack)
        if expression:
            # edit expression to avoid forbiden characters
            expression = self._convert_expression_to_index(expression)
            pt = pt.apply_expression(expression)
            # transform expression back
            pt.band_descriptions = [
                self._convert_expression_from_index(b) for b in pt.band_descriptions
            ]

        pt.band_names = [f"b{ix + 1}" for ix in range(pt.count)]
        pt.assets = [self.input]

        return pt

    def feature(  # type: ignore
        self,
        shape: dict,
        shape_crs: CRS = WGS84_CRS,
        variables: list[str] | None = None,
        expression: str | None = None,
        sel: list[str] | None = None,
        max_size: int | None = 1024,
        height: int | None = None,
        width: int | None = None,
        dst_crs: CRS | None = None,
        **kwargs: Any,
    ) -> ImageData:
        """Read part of a dataset defined by a geojson feature."""

        dst_crs = dst_crs or shape_crs

        # Get BBOX of the polygon
        bbox = featureBounds(shape)

        bounds_in_dst_crs = (
            transform_bounds(shape_crs, dst_crs, *bbox, densify_pts=21)
            if dst_crs != shape_crs
            else bbox
        )

        img_stack: list[ImageData] = []

        if variables and expression:
            warnings.warn(
                "Both expression and assets passed; expression will overwrite assets parameter.",
                ExpressionMixingWarning,
                stacklevel=2,
            )

        if expression:
            variables = self.parse_expression(expression)

        if not variables:
            raise MissingVariables(
                "`variables` must be passed via `expression` or `variables` options."
            )

        for gv in variables:
            group, variable = gv.split(":") if ":" in gv else ("/", gv)
            with GeoArrayReader(
                input=self._get_variable(
                    group,
                    variable,
                    sel=sel,
                    bounds=bounds_in_dst_crs,
                    height=height,
                    width=width,
                    max_size=max_size,
                    dst_crs=dst_crs,
                ),
                tms=self.tms,
                options={},
            ) as da:
                img = da.feature(
                    shape,
                    dst_crs=dst_crs,
                    shape_crs=shape_crs,
                    max_size=max_size,
                    height=height,
                    width=width,
                    **kwargs,
                )
                if expression:
                    if len(img.band_names) > 1:
                        raise InvalidExpression(
                            "Can't use `expression` for multidim dataset: the variable has "
                            f"{len(img.band_names)} bands. Select a single slice with `sel=` "
                            "(e.g. `sel=time=...`)."
                        )
                    # NOTE: create band_names in form of Var{ix} used later for expressions
                    img.band_names = [self._variable_idx[gv]]

                if len(img.band_names) > 1 or sel:
                    img.band_descriptions = [f"{gv}|{b}" for b in img.band_descriptions]
                else:
                    img.band_descriptions = [gv]

                img_stack.append(img)

        img = ImageData.create_from_list(img_stack)

        if expression:
            # NOTE: translate expression from {group:variable} to Var{ix}
            expression = self._convert_expression_to_index(expression)

            # NOTE: `apply_expression` method uses band_names (e.g b1) not band_descriptions
            img = img.apply_expression(expression)

            # NOTE: transform expression back
            img.band_descriptions = [
                self._convert_expression_from_index(b) for b in img.band_descriptions
            ]

        img.band_names = [f"b{ix + 1}" for ix in range(img.count)]
        img.assets = [self.input]

        return img


def calculate_output_transform(
    crs: CRS,
    bounds: BBox,
    height: int,
    width: int,
    out_crs: CRS,
    *,
    out_bounds: BBox | None = None,
    out_max_size: int | None = None,
    out_height: int | None = None,
    out_width: int | None = None,
) -> Affine:
    """Calculate Reprojected Dataset transform."""
    # 1. get the `whole` reprojected dataset transfrom, shape and bounds
    dst_transform, dst_width, dst_height = calculate_default_transform(
        crs,
        out_crs,
        width,
        height,
        *bounds,
    )

    # If no bounds we assume the full dataset bounds
    out_bounds = out_bounds or array_bounds(dst_height, dst_width, dst_transform)

    # output Bounds
    w, s, e, n = out_bounds

    # adjust dataset virtual output shape/transform
    dst_width = max(1, round((e - w) / dst_transform.a))
    dst_height = max(1, round((s - n) / dst_transform.e))

    # Output Transform in Output CRS
    dst_transform = from_bounds(w, s, e, n, dst_width, dst_height)

    # 2. adjust output size based on max_size if
    # - not input width/height
    # - max_size < dst_width and dst_height
    if out_max_size:
        out_height, out_width = _get_width_height(out_max_size, dst_height, dst_width)

    elif out_height or out_width:
        if not out_height or not out_width:
            # get the size's ratio of the reprojected dataset
            ratio = dst_height / dst_width
            if out_width:
                out_height = math.ceil(out_width * ratio)
            else:
                out_width = math.ceil(out_height / ratio)

    out_height = out_height or dst_height
    out_width = out_width or dst_width

    # Get the transform in the Dataset CRS
    transform, _, _ = calculate_default_transform(
        out_crs,
        crs,
        out_width,
        out_height,
        *out_bounds,
    )

    return transform

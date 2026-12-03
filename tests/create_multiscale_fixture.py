#!/usr/bin/env python3
"""
Script to create a optimized pyramid test fixture that mimics the new S2 optimization structure.
"""

import math
import os
import shutil
from datetime import datetime
from typing import Any, Literal

import numpy as np
import rioxarray  # noqa: F401
import xarray as xr
import zarr
from affine import Affine
from pyproj import CRS
from xarray.backends.zarr import FillValueCoder
from zarr.codecs import BloscCodec, CastValue, ScaleOffset

spatial_conventions = {
    "schema_url": "https://raw.githubusercontent.com/zarr-conventions/spatial/refs/tags/v1/schema.json",
    "spec_url": "https://github.com/zarr-conventions/spatial/blob/v1/README.md",
    "uuid": "689b58e2-cf7b-45e0-9fff-9cfc0883d6b4",
    "name": "spatial:",
    "description": "Spatial coordinate information",
}
proj_conventions = {
    "schema_url": "https://raw.githubusercontent.com/zarr-experimental/geo-proj/refs/tags/v1/schema.json",
    "spec_url": "https://github.com/zarr-experimental/geo-proj/blob/v1/README.md",
    "uuid": "f17cb550-5864-4468-aeb7-f3180cfb622f",
    "name": "proj:",
    "description": "Coordinate reference system information for geospatial data",
}
multiscale_conventions = {
    "schema_url": "https://raw.githubusercontent.com/zarr-conventions/multiscales/refs/tags/v1/schema.json",
    "spec_url": "https://github.com/zarr-conventions/multiscales/blob/v1/README.md",
    "uuid": "d35379db-88df-4056-af3a-620245f8e347",
    "name": "multiscales",
    "description": "Multiscale layout of zarr datasets",
}


def create_geozarr_fixture(  # noqa: C901
    fixture_path: str,
    version: Literal["v0", "v1"] = "v0",
    with_time: bool = False,
):
    """Create a optimized pyramid fixture with different variables at different scales."""
    if os.path.exists(fixture_path):
        shutil.rmtree(fixture_path)

    # Create zarr store
    store = zarr.open(fixture_path, mode="w")

    # Define CRS and transform (similar to existing fixture)
    crs = CRS.from_epsg(32633)  # WGS 84 / UTM zone 33N

    # Create compressor for encoding
    compressor = BloscCodec(cname="zstd", clevel=3, shuffle="shuffle", blocksize=0)

    def create_encoding(ds, spatial_chunk=64):
        """Create encoding for dataset variables."""
        encoding = {}
        for var in ds.data_vars:
            data_shape = ds[var].shape
            if len(data_shape) >= 2:
                chunk_y = min(spatial_chunk, data_shape[-2])
                chunk_x = min(spatial_chunk, data_shape[-1])
                chunks = (chunk_y, chunk_x)
            else:
                chunks = (min(spatial_chunk, data_shape[-1]),)

            encoding[var] = {"compressors": [compressor], "chunks": chunks}

        # Add coordinate encoding
        for coord in ds.coords:
            encoding[coord] = {"compressors": None}

        return encoding

    # Base spatial parameters
    base_x_10m = np.arange(500000, 510000, 10).tolist()  # 10m pixel size
    base_y_10m = np.arange(4200000, 4190000, -10).tolist()

    base_x_20m = np.arange(500000, 510000, 20).tolist()  # 20m pixel size
    base_y_20m = np.arange(4200000, 4190000, -20).tolist()

    base_x_60m = np.arange(500000, 510000, 60).tolist()  # 60m pixel size
    base_y_60m = np.arange(4200000, 4190000, -60).tolist()

    base_x_120m = np.arange(500000, 510000, 120).tolist()  # 120m pixel size
    base_y_120m = np.arange(4200000, 4190000, -120).tolist()

    # Create root group with multiscales metadata
    if version == "v0":
        root_attrs = {
            "multiscales": {
                "tile_matrix_set": {
                    "crs": f"EPSG:{crs.to_epsg()}",
                    "tileMatrices": [
                        {
                            "id": "0",
                            "cellSize": 10.0,
                            "pointOfOrigin": [500000, 4200000],
                            "matrixWidth": math.ceil(len(base_x_10m) / 64),
                            "matrixHeight": math.ceil(len(base_y_10m) / 64),
                            "tileWidth": 64,
                            "tileHeight": 64,
                        },  # 10m
                        {
                            "id": "1",
                            "cellSize": 20.0,
                            "pointOfOrigin": [500000, 4200000],
                            "matrixWidth": math.ceil(len(base_x_20m) / 64),
                            "matrixHeight": math.ceil(len(base_y_20m) / 64),
                            "tileWidth": 64,
                            "tileHeight": 64,
                        },  # 20m
                        {
                            "id": "2",
                            "cellSize": 60.0,
                            "pointOfOrigin": [500000, 4200000],
                            "matrixWidth": math.ceil(len(base_x_60m) / 64),
                            "matrixHeight": math.ceil(len(base_y_60m) / 64),
                            "tileWidth": 64,
                            "tileHeight": 64,
                        },  # 60m
                        {
                            "id": "3",
                            "cellSize": 120.0,
                            "pointOfOrigin": [500000, 4200000],
                            "matrixWidth": math.ceil(len(base_x_120m) / 64),
                            "matrixHeight": math.ceil(len(base_y_120m) / 64),
                            "tileWidth": 64,
                            "tileHeight": 64,
                        },  # 120m
                    ],
                }
            }
        }
    elif version == "v1":
        # Create root group with multiscales metadata
        root_attrs = {
            "zarr_conventions": [
                spatial_conventions,
                proj_conventions,
                multiscale_conventions,
            ],
            "multiscales": {
                "layout": [
                    {
                        "asset": "r10m",
                        "spatial:shape": [1000, 1000],
                        "spatial:transform": [10.0, 0.0, 500000, 0.0, -10.0, 4200000],
                    },
                    {
                        "asset": "r20m",
                        "derived_from": "r10m",
                        "transform": {"scale": [2.0, 2.0], "translation": [0.0, 0.0]},
                        "spatial:shape": [500, 500],
                        "spatial:transform": [20.0, 0.0, 500000, 0.0, -20.0, 4200000],
                    },
                    {
                        "asset": "r60m",
                        "derived_from": "r20m",
                        "transform": {"scale": [3.0, 3.0], "translation": [0.0, 0.0]},
                        "spatial:shape": [167, 167],
                        "spatial:transform": [60.0, 0.0, 500000, 0.0, -60.0, 4200000],
                    },
                    {
                        "asset": "r120m",
                        "derived_from": "r60m",
                        "transform": {"scale": [2.0, 2.0], "translation": [0.0, 0.0]},
                        "spatial:shape": [84, 84],
                        "spatial:transform": [120.0, 0.0, 500000, 0.0, -120.0, 4200000],
                    },
                ],
                "resampling_method": "average",
            },
            "spatial:dimensions": ["y", "x"],
            "spatial:bbox": [500000, 4190000, 510000, 4200000],
            "spatial:registration": "pixel",
            "proj:code": "EPSG:32633",
        }
    else:
        raise ValueError(f"Unsupported version: {version}")

    # Create measurements/reflectance group
    reflectance_group = store.create_group("measurements/reflectance")
    reflectance_group.attrs.update(root_attrs)

    def create_data_array_v0(
        name,
        x_coords,
        y_coords,
        scale_factor=0.0001,
        offset=-0.1,
        with_time=False,
    ):
        """Create a synthetic data array."""
        height, width = len(y_coords), len(x_coords)
        # Create synthetic but realistic reflectance data
        data = np.random.uniform(1000, 8000, (height, width)).astype(np.uint16)

        if with_time:
            data = np.expand_dims(data, axis=0)  # create 3d array
            data = np.repeat(data, 2, axis=0)  # replicate array on the time dimension
            coords = {
                "y": y_coords,
                "x": x_coords,
                "time": [
                    datetime(2022, 1, 1),
                    datetime(2022, 1, 2),
                ],
            }
            dims = ["time", "y", "x"]

        else:
            coords = {"y": y_coords, "x": x_coords}
            dims = ["y", "x"]

        da = xr.DataArray(
            data,
            coords=coords,
            dims=dims,
            name=name,
            attrs={
                "long_name": f"BOA reflectance from MSI acquisition at spectral band {name}",
                "units": "digital_counts",
                "scale_factor": scale_factor,
                "add_offset": offset,
                "valid_min": 1,
                "valid_max": 65535,
                "fill_value": 0,
                "proj:epsg": crs.to_epsg(),
                "proj:transform": [
                    x_coords[1] - x_coords[0],
                    0.0,
                    x_coords[0],
                    0.0,
                    y_coords[1] - y_coords[0],
                    y_coords[0],
                ],
                "proj:shape": [height, width],
                "proj:bbox": [x_coords[0], y_coords[-1], x_coords[-1], y_coords[0]],
            },
        )

        # Set CRS and spatial dimensions
        da = da.rio.write_crs(crs)
        da = da.rio.set_spatial_dims(x_dim="x", y_dim="y")

        return da

    def create_data_array_v1(
        name,
        x_coords,
        y_coords,
        scale_factor=0.0001,
        offset=-0.1,
        with_time=False,
    ):
        """Create a synthetic data array."""
        height, width = len(y_coords), len(x_coords)
        # Create synthetic but realistic reflectance data
        data = np.random.uniform(1000, 8000, (height, width)).astype(np.uint16)

        if with_time:
            data = np.expand_dims(data, axis=0)  # create 3d array
            data = np.repeat(data, 2, axis=0)  # replicate array on the time dimension
            coords = {
                "y": y_coords,
                "x": x_coords,
                "time": [
                    datetime(2022, 1, 1),
                    datetime(2022, 1, 2),
                ],
            }
            dims = ["time", "y", "x"]

        else:
            coords = {"y": y_coords, "x": x_coords}
            dims = ["y", "x"]

        da = xr.DataArray(
            data,
            coords=coords,
            dims=dims,
            name=name,
            attrs={
                "zarr_conventions": [
                    {
                        "uuid": "d35379db-88df-4056-af3a-620245f8e347",
                        "schema_url": "https://raw.githubusercontent.com/zarr-conventions/multiscales/refs/tags/v1/schema.json",
                        "spec_url": "https://github.com/zarr-conventions/multiscales/blob/v1/README.md",
                        "name": "multiscales",
                        "description": "Multiscale layout of zarr datasets",
                    },
                    {
                        "uuid": "689b58e2-cf7b-45e0-9fff-9cfc0883d6b4",
                        "schema_url": "https://raw.githubusercontent.com/zarr-conventions/spatial/refs/tags/v1/schema.json",
                        "spec_url": "https://github.com/zarr-conventions/spatial/blob/v1/README.md",
                        "name": "spatial:",
                        "description": "Spatial coordinate and transformation information",
                    },
                    {
                        "uuid": "f17cb550-5864-4468-aeb7-f3180cfb622f",
                        "schema_url": "https://raw.githubusercontent.com/zarr-experimental/geo-proj/refs/tags/v1/schema.json",
                        "spec_url": "https://github.com/zarr-experimental/geo-proj/blob/v1/README.md",
                        "name": "proj:",
                        "description": "Coordinate reference system information for geospatial data",
                    },
                ],
                "long_name": f"BOA reflectance from MSI acquisition at spectral band {name}",
                "units": "digital_counts",
                "scale_factor": scale_factor,
                "add_offset": offset,
                "valid_min": 1,
                "valid_max": 65535,
                "fill_value": 0,
                "proj:code": f"EPSG:{crs.to_epsg()}",
                "spatial:dimensions": ["y", "x"],
                "spatial:transform": [
                    x_coords[1] - x_coords[0],
                    0.0,
                    x_coords[0],
                    0.0,
                    y_coords[1] - y_coords[0],
                    y_coords[0],
                ],
                "spatial:shape": [height, width],
                "spatial:bbox": [x_coords[0], y_coords[-1], x_coords[-1], y_coords[0]],
                "spatial:registration": "pixel",
            },
        )

        # Set CRS and spatial dimensions
        da = da.rio.write_crs(crs)
        da = da.rio.set_spatial_dims(x_dim="x", y_dim="y")

        return da

    def create_coord_arrays(x_coords, y_coords) -> dict[str, xr.DataArray]:
        """Create coordinate arrays."""
        x_da = xr.DataArray(
            x_coords,
            coords={"x": x_coords},
            dims=["x"],
            attrs={
                "standard_name": "projection_x_coordinate",
                "units": "m",
                "long_name": "x coordinate of projection",
            },
        )

        y_da = xr.DataArray(
            y_coords,
            coords={"y": y_coords},
            dims=["y"],
            attrs={
                "standard_name": "projection_y_coordinate",
                "units": "m",
                "long_name": "y coordinate of projection",
            },
        )
        return {"x": x_da, "y": y_da}

    # Level 0 (10m): Only native 10m bands
    print("Creating Level 0 (10m) with bands: b02, b03, b04, b08")

    coords = create_coord_arrays(base_x_10m, base_y_10m)

    create_data_array = (
        create_data_array_v0 if version == "v0" else create_data_array_v1
    )

    # Native 10m bands
    bands_10m = {}
    for band in ["b02", "b03", "b04", "b08"]:
        bands_10m[band] = create_data_array(
            band, base_x_10m, base_y_10m, with_time=with_time
        )

    # Create level 0 dataset
    level_0_ds = xr.Dataset({**bands_10m, **coords})

    # Set CRS at dataset level
    level_0_ds = level_0_ds.rio.write_crs(crs)
    level_0_ds = level_0_ds.rio.set_spatial_dims(x_dim="x", y_dim="y")

    # Set grid_mapping attributes
    level_0_ds.attrs["grid_mapping"] = "spatial_ref"
    for var in ["b02", "b03", "b04", "b08"]:
        level_0_ds[var].attrs["grid_mapping"] = "spatial_ref"

    if version == "v0":
        level_0_ds.attrs["pyramid_level"] = 0
        level_0_ds.attrs["resolution_meters"] = 10
        group_name = "0"
    else:
        group_name = "r10m"

    # Create encoding and write level 0
    encoding_0 = create_encoding(level_0_ds)
    level_0_ds.to_zarr(
        fixture_path,
        group=f"measurements/reflectance/{group_name}",
        mode="w",
        consolidated=True,
        zarr_format=3,
        encoding=encoding_0,
    )

    # Level 1 (20m): All bands (native 20m + downsampled 10m)
    print("Creating Level 1 (20m) with all bands")

    coords = create_coord_arrays(base_x_20m, base_y_20m)

    # All bands at 20m resolution
    bands_20m = {}
    for band in ["b02", "b03", "b04", "b05", "b06", "b07", "b08", "b11", "b12", "b8a"]:
        bands_20m[band] = create_data_array(
            band, base_x_20m, base_y_20m, with_time=with_time
        )

    level_1_ds = xr.Dataset({**bands_20m, **coords})

    # Set CRS at dataset level
    level_1_ds = level_1_ds.rio.write_crs(crs)
    level_1_ds = level_1_ds.rio.set_spatial_dims(x_dim="x", y_dim="y")

    # Set grid_mapping attributes
    level_1_ds.attrs["grid_mapping"] = "spatial_ref"
    for var in ["b02", "b03", "b04", "b05", "b06", "b07", "b08", "b11", "b12", "b8a"]:
        level_1_ds[var].attrs["grid_mapping"] = "spatial_ref"

    if version == "v0":
        level_1_ds.attrs["pyramid_level"] = 1
        level_1_ds.attrs["resolution_meters"] = 20
        group_name = "1"
    else:
        group_name = "r20m"

    # Create encoding and write level 1
    encoding_1 = create_encoding(level_1_ds)
    level_1_ds.to_zarr(
        fixture_path,
        group=f"measurements/reflectance/{group_name}",
        mode="a",
        consolidated=True,
        zarr_format=3,
        encoding=encoding_1,
    )

    # Level 2 (60m): All bands
    print("Creating Level 2 (60m) with all bands")

    coords = create_coord_arrays(base_x_60m, base_y_60m)

    # All bands at 60m resolution
    bands_60m = {}
    for band in ["b02", "b03", "b04", "b05", "b06", "b07", "b08", "b11", "b12", "b8a"]:
        bands_60m[band] = create_data_array(
            band, base_x_60m, base_y_60m, with_time=with_time
        )

    level_2_ds = xr.Dataset({**bands_60m, **coords})

    # Set CRS at dataset level
    level_2_ds = level_2_ds.rio.write_crs(crs)
    level_2_ds = level_2_ds.rio.set_spatial_dims(x_dim="x", y_dim="y")

    # Set grid_mapping attributes
    level_2_ds.attrs["grid_mapping"] = "spatial_ref"
    for var in ["b02", "b03", "b04", "b05", "b06", "b07", "b08", "b11", "b12", "b8a"]:
        level_2_ds[var].attrs["grid_mapping"] = "spatial_ref"

    if version == "v0":
        level_2_ds.attrs["pyramid_level"] = 2
        level_2_ds.attrs["resolution_meters"] = 60
        group_name = "2"
    else:
        group_name = "r60m"

    # Create encoding and write level 2
    encoding_2 = create_encoding(level_2_ds)
    level_2_ds.to_zarr(
        fixture_path,
        group=f"measurements/reflectance/{group_name}",
        mode="a",
        consolidated=True,
        zarr_format=3,
        encoding=encoding_2,
    )

    # Level 3 (120m): All bands (downsampled from level 2)
    print("Creating Level 3 (120m) with all bands")

    coords = create_coord_arrays(base_x_120m, base_y_120m)

    # All bands at 120m resolution
    bands_120m = {}
    for band in ["b02", "b03", "b04", "b05", "b06", "b07", "b08", "b11", "b12", "b8a"]:
        bands_120m[band] = create_data_array(
            band, base_x_120m, base_y_120m, with_time=with_time
        )

    level_3_ds = xr.Dataset({**bands_120m, **coords})

    # Set CRS at dataset level
    level_3_ds = level_3_ds.rio.write_crs(crs)
    level_3_ds = level_3_ds.rio.set_spatial_dims(x_dim="x", y_dim="y")

    # Set grid_mapping attributes
    level_3_ds.attrs["grid_mapping"] = "spatial_ref"
    for var in ["b02", "b03", "b04", "b05", "b06", "b07", "b08", "b11", "b12", "b8a"]:
        level_3_ds[var].attrs["grid_mapping"] = "spatial_ref"

    if version == "v0":
        level_3_ds.attrs["pyramid_level"] = 3
        level_3_ds.attrs["resolution_meters"] = 120
        group_name = "3"
    else:
        group_name = "r120m"

    # Create encoding and write level 3
    encoding_3 = create_encoding(level_3_ds)
    level_3_ds.to_zarr(
        fixture_path,
        group=f"measurements/reflectance/{group_name}",
        mode="a",
        consolidated=True,
        zarr_format=3,
        encoding=encoding_3,
    )
    print(f"✅ Created GeoZarr ({version}) fixture at {fixture_path}")
    print("Structure:")
    print("  - Level 0 (10m): b02, b03, b04, b08 only")
    print("  - Level 1 (20m): all bands")
    print("  - Level 2 (60m): all bands")
    print("  - Level 3 (120m): all bands")

    return fixture_path


def create_zarr_with_scale_offset(path: str) -> None:
    """Create a zarr archive."""
    arr = np.random.rand(1800, 3600)
    arr = np.expand_dims(arr, axis=0)  # create 3d array
    arr = np.repeat(arr, 2, axis=0)
    arr[:, 0:50, 0:50] = 0  # we set the top-left corner to 0

    scale_offset_codec = ScaleOffset(offset=-0.1, scale=10000)
    cast_value_codec = CastValue(
        data_type="uint16",
        rounding="nearest-even",
    )

    attributes: dict[str, Any] = {}
    attributes["zarr_conventions"] = [
        spatial_conventions,
        proj_conventions,
    ]
    attributes.update(
        {
            "spatial:dimensions": ["y", "x"],
            "spatial:transform": list(
                Affine.translation(-180, 90) * Affine.scale(0.1, -0.1)
            ),
            "spatial:bbox": [-180.0, -90.0, 180.0, 90.0],
            "proj:code": "EPSG:4326",
        }
    )

    root = zarr.open_group(path, mode="w", zarr_format=3, attributes=attributes)

    array_attributes = attributes.copy()
    array_attributes.update(
        {
            "valid_min": float(arr.min()),
            "valid_max": float(arr.max()),
            "_FillValue": FillValueCoder.encode(0.0, dtype=np.dtype("float32")),
        }
    )

    # Create the main dataset array
    dataset = root.create_array(
        "dataset",
        shape=arr.shape,
        chunks=(1, 64, 64),
        dtype="float32",
        fill_value=0.0,
        filters=(scale_offset_codec, cast_value_codec),
        dimension_names=["time", "y", "x"],
        attributes=array_attributes,
    )
    dataset[:] = arr

    # Create coordinate arrays
    # NOTE: in Xarray/rioxarray world they consider the node coordinate (center of pixel)
    x_coords = np.arange(-179.9, 180.1, 0.1)
    root.create_array(
        "x",
        data=x_coords,
        dimension_names=["x"],
    )

    # NOTE: in Xarray/rioxarray world they consider the node coordinate (center of pixel)
    y_coords = np.arange(89.9, -90.1, -0.1)
    root.create_array(
        "y",
        data=y_coords,
        dimension_names=["y"],
    )

    time_coords = np.array(["2022-01-01", "2022-01-02"], dtype="datetime64[D]")
    root.create_array(
        "time",
        data=time_coords,
        dimension_names=["time"],
    )

    # Write consolidated metadata
    zarr.consolidate_metadata(root.store)


S3_OLCI_SPATIAL_CONVENTION = {
    "uuid": "689b58e2-cf7b-45e0-9fff-9cfc0883d6b4",
    "schema_url": "https://raw.githubusercontent.com/zarr-conventions/spatial/refs/tags/v0.1/schema.json",
    "spec_url": "https://github.com/zarr-conventions/spatial/blob/v0.1/README.md",
    "name": "spatial",
    "description": "Spatial coordinate information",
}
S3_OLCI_PROJ_CONVENTION = {
    "uuid": "f17cb550-5864-4468-aeb7-f3180cfb622f",
    "schema_url": "https://raw.githubusercontent.com/zarr-conventions/proj/refs/tags/v0.1/schema.json",
    "spec_url": "https://github.com/zarr-conventions/proj/blob/v0.1/README.md",
    "name": "proj",
    "description": "Coordinate reference system information for geospatial data",
}
S3_OLCI_MULTISCALES_CONVENTION = {
    "uuid": "d35379db-88df-4056-af3a-620245f8e347",
    "schema_url": "https://raw.githubusercontent.com/zarr-conventions/multiscales/refs/tags/v0.1/schema.json",
    "spec_url": "https://github.com/zarr-conventions/multiscales/blob/v0.1/README.md",
    "name": "multiscales",
    "description": "Multiscale layout of zarr datasets",
}
# Rotated-pole sensor grid CRS of the original S3B OLCI L1 EFR product
S3_OLCI_WKT2 = 'GEOGCRS["unnamed",BASEGEOGCRS["unknown",DATUM["World Geodetic System 1984",ELLIPSOID["WGS 84",6378137,298.257223563,LENGTHUNIT["metre",1]],ID["EPSG",6326]],PRIMEM["Greenwich",0,ANGLEUNIT["degree",0.0174532925199433],ID["EPSG",8901]]],DERIVINGCONVERSION["unknown",METHOD["PROJ ob_tran o_proj=longlat"],PARAMETER["o_lon_p",64.390283936,ANGLEUNIT["degree",0.0174532925199433,ID["EPSG",9122]]],PARAMETER["o_lat_p",14.054149158,ANGLEUNIT["degree",0.0174532925199433,ID["EPSG",9122]]],PARAMETER["lon_0",-237.019757713,ANGLEUNIT["degree",0.0174532925199433,ID["EPSG",9122]]]],CS[ellipsoidal,2],AXIS["longitude",east,ORDER[1],ANGLEUNIT["degree",0.0174532925199433,ID["EPSG",9122]]],AXIS["latitude",north,ORDER[2],ANGLEUNIT["degree",0.0174532925199433,ID["EPSG",9122]]]]'
# Full resolution (r0) affine of the original product (4091 x 4865 pixels)
S3_OLCI_TRANSFORM = [
    3.5985169334394056e-05,
    -0.002663659185778917,
    4.170103242722308,
    -0.0024242720356719926,
    -4.4262647877262896e-05,
    12.163940844632686,
]
S3_OLCI_SHAPE = (4091, 4865)
S3_OLCI_SCALE_FACTORS = [
    0.013634907081723213,
    0.011490973643958569,
    0.012588496319949627,
    0.011396283283829689,
    0.012233924120664597,
    0.010038239881396294,
    0.01056649163365364,
    0.008974685333669186,
    0.009690877981483936,
    0.008986380882561207,
    0.008361034095287323,
    0.007491027936339378,
    0.007861301302909851,
    0.007529641035944223,
    0.00788309145718813,
    0.007152478210628033,
    0.006055756937712431,
    0.0060341269709169865,
    0.0055409627966582775,
    0.005095385946333408,
    0.004291551187634468,
]


def create_s3_olci_fixture(path: str, reduction: int = 16) -> str:  # noqa: C901
    """Create a reduced replica of a Sentinel-3 OLCI L1 EFR GeoZarr product (measurements only).

    Mirrors the structure and metadata of
    `S3B_OL_1_EFR____20261120T075213_20261120T075513_20261121T084519_0179_127_092_2520_ESA_O_NT_004.zarr`:
    a `measurements` group with a 4-level multiscales layout (r0..r3) on a rotated-pole
    sensor grid (non north-up affine), 21 `oaXX_radiance` bands, latitude/longitude/altitude
    2D coordinates, a per-row `time_stamp` and an `orphans` group.

    The r0 grid is `reduction` times coarser than the original while covering the same extent.
    Radiance values are synthetic but consistent across levels, and the top-left corner
    (first 1/16th of rows and columns) is set to the fill value (65535).
    """
    from pyproj import Transformer

    if os.path.exists(path):
        shutil.rmtree(path)

    rng = np.random.default_rng(42)
    compressor = BloscCodec(cname="zstd", clevel=3, shuffle="shuffle", blocksize=0)

    a, b, c, d, e, f = S3_OLCI_TRANSFORM
    r0_shape = (
        math.ceil(S3_OLCI_SHAPE[0] / reduction),
        math.ceil(S3_OLCI_SHAPE[1] / reduction),
    )
    levels = []
    for i in range(4):
        res = reduction * 2**i
        shape = (r0_shape[0] // 2**i, r0_shape[1] // 2**i)
        transform = [a * res, b * res, c, d * res, e * res, f]
        levels.append((f"r{i}", shape, transform))

    def bbox(shape, transform):
        ta, tb, tc, td, te, tf = transform
        rows, cols = shape
        xs = [tc + ta * col + tb * row for row in (0, rows) for col in (0, cols)]
        ys = [tf + td * col + te * row for row in (0, rows) for col in (0, cols)]
        return [min(xs), min(ys), max(xs), max(ys)]

    to_wgs84 = Transformer.from_crs(S3_OLCI_WKT2, "EPSG:4326", always_xy=True)

    _, r0_shp, r0_transform = levels[0]
    root = zarr.open_group(
        path,
        mode="w",
        zarr_format=3,
        attributes={
            "zarr_conventions": [S3_OLCI_SPATIAL_CONVENTION, S3_OLCI_PROJ_CONVENTION],
            "spatial:bbox": [
                25.12703460142894,
                18.345372000001934,
                40.73953615559529,
                31.645721082071642,
            ],
            "proj:code": "EPSG:4326",
        },
    )

    spatial_attrs = {
        "spatial:dimensions": ["rows", "columns"],
        "spatial:registration": "pixel",
        "spatial:bbox": bbox(r0_shp, r0_transform),
    }
    measurements = root.create_group(
        "measurements",
        attributes={
            "multiscales": {
                "layout": [
                    {
                        "asset": name,
                        **(
                            {
                                "derived_from": levels[i - 1][0],
                                "transform": {
                                    "scale": [2, 2],
                                    "translation": [0.0, 0.0],
                                },
                            }
                            if i
                            else {}
                        ),
                        "spatial:transform": transform,
                        "spatial:shape": list(shape),
                    }
                    for i, (name, shape, transform) in enumerate(levels)
                ],
                "resampling_method": "average",
            },
            "zarr_conventions": [
                S3_OLCI_MULTISCALES_CONVENTION,
                S3_OLCI_SPATIAL_CONVENTION,
                S3_OLCI_PROJ_CONVENTION,
            ],
            **spatial_attrs,
            "proj:wkt2": S3_OLCI_WKT2,
            "sensor_grid_crs": {
                "model": "rotated-pole",
                "reference_surface": "ellipsoid",
                "fit_rmse_pixels": 0.538,
                "fit_max_pixels": 2.361,
            },
        },
    )

    start = np.datetime64("2026-11-20T07:52:13", "ns").astype("int64")
    end = np.datetime64("2026-11-20T07:55:13", "ns").astype("int64")

    for name, shape, transform in levels:
        rows, cols = shape
        chunks = (min(128, rows), min(128, cols))
        group = measurements.create_group(
            name,
            attributes={
                "coordinates": "altitude time_stamp",
                **spatial_attrs,
                "spatial:bbox": bbox(shape, transform),
                "spatial:transform": transform,
                "spatial:shape": list(shape),
                "zarr_conventions": [
                    S3_OLCI_SPATIAL_CONVENTION,
                    S3_OLCI_PROJ_CONVENTION,
                ],
                "proj:wkt2": S3_OLCI_WKT2,
            },
        )

        # Normalized pixel-center coordinates, shared by all levels
        v, u = np.meshgrid(
            (np.arange(rows) + 0.5) / rows,
            (np.arange(cols) + 0.5) / cols,
            indexing="ij",
        )
        nodata = (v < 1 / 16) & (u < 1 / 16)

        for band, scale in enumerate(S3_OLCI_SCALE_FACTORS, start=1):
            radiance = (
                40 + 60 * u + 30 * v + 10 * np.sin(6 * u + band / 3) * np.cos(4 * v)
            ) * (1 - band / 40)
            data = np.clip(np.round(radiance / scale), 0, 65534).astype("uint16")
            data[nodata] = 65535
            group.create_array(
                f"oa{band:02d}_radiance",
                data=data,
                chunks=chunks,
                fill_value=65535,
                compressors=compressor,
                dimension_names=["rows", "columns"],
                attributes={
                    "coordinates": "latitude longitude",
                    "long_name": f"TOA radiance for OLCI acquisition band {band:02d}",
                    "standard_name": "toa_upwelling_spectral_radiance",
                    "units": "mW.m-2.sr-1.nm-1",
                    "valid_min": 0,
                    "valid_max": 65534,
                    "scale_factor": scale,
                    "add_offset": 0.0,
                    "short_name": f"oa{band:02d}_radiance",
                    "_FillValue": 65535,
                },
            )

        ta, tb, tc, td, te, tf = transform
        col_idx, row_idx = np.meshgrid(
            np.arange(cols) + 0.5, np.arange(rows) + 0.5, indexing="xy"
        )
        lon, lat = to_wgs84.transform(
            tc + ta * col_idx + tb * row_idx,
            tf + td * col_idx + te * row_idx,
        )
        for coord, values, standard_name, units, valid in [
            ("latitude", lat, "latitude", "degrees_north", 90000000),
            ("longitude", lon, "longitude", "degrees_east", 180000000),
        ]:
            group.create_array(
                coord,
                data=np.round(values * 1e6).astype("int32"),
                chunks=chunks,
                fill_value=0,
                compressors=compressor,
                dimension_names=["rows", "columns"],
                attributes={
                    "long_name": f"DEM corrected {coord}",
                    "standard_name": standard_name,
                    "units": units,
                    "valid_min": -valid,
                    "valid_max": valid,
                    "fill_value": -2147483648,
                    "scale_factor": 1e-06,
                    "dtype": "<i4",
                },
            )

        group.create_array(
            "altitude",
            data=(200 + 300 * u * v + rng.normal(0, 5, shape)).astype("int16"),
            chunks=chunks,
            fill_value=0,
            compressors=compressor,
            dimension_names=["rows", "columns"],
            attributes={
                "long_name": "DEM corrected altitude",
                "standard_name": "altitude",
                "units": "m",
                "valid_min": -1000,
                "valid_max": 9000,
                "fill_value": -32768,
                "dtype": "<i2",
            },
        )

        group.create_array(
            "time_stamp",
            data=np.linspace(start, end, rows).astype("int64"),
            chunks=(chunks[0],),
            fill_value=0,
            compressors=compressor,
            dimension_names=["rows"],
            attributes={
                "long_name": "elapsed time since 01 Jan 2000 00:00:00 as time stamp for each row",
                "standard_name": "time",
                "fill_value": -1,
                "units": "nanoseconds since 1970-01-01",
                "calendar": "proleptic_gregorian",
            },
        )

    # Orphans: pixels removed from the instrument grid, (rows, removed_pixels) arrays
    rows = r0_shp[0]
    removed = 8
    orphans = measurements.create_group(
        "orphans", attributes={"coordinates": "altitude"}
    )
    orphans.create_array(
        "removed_pixels",
        data=np.arange(removed, dtype="int64"),
        fill_value=0,
        compressors=None,
        dimension_names=["removed_pixels"],
        attributes={"long_name": "maximum removed pixels per line", "dtype": "<i8"},
    )
    orphan_chunks = (min(128, rows), removed)
    for band, scale in enumerate(S3_OLCI_SCALE_FACTORS, start=1):
        orphans.create_array(
            f"oa{band:02d}_radiance",
            data=rng.integers(3000, 9000, (rows, removed)).astype("uint16"),
            chunks=orphan_chunks,
            fill_value=65535,
            compressors=compressor,
            dimension_names=["rows", "removed_pixels"],
            attributes={
                "coordinates": "latitude longitude",
                "long_name": f"radiance in removed pixels for OLCI acquisition band {band:02d}",
                "standard_name": "toa_upwelling_spectral_radiance",
                "units": "mW.m-2.sr-1.nm-1",
                "valid_min": 0,
                "valid_max": 65534,
                "scale_factor": scale,
                "add_offset": 0.0,
                "short_name": f"oa{band:02d}_radiance_orphans",
                "_FillValue": 65535,
            },
        )
    for coord, low, high, standard_name, units, valid in [
        ("latitude", 18_000_000, 32_000_000, "latitude", "degrees_north", 90000000),
        ("longitude", 25_000_000, 41_000_000, "longitude", "degrees_east", 180000000),
    ]:
        orphans.create_array(
            coord,
            data=rng.integers(low, high, (rows, removed)).astype("int32"),
            chunks=orphan_chunks,
            fill_value=0,
            compressors=compressor,
            dimension_names=["rows", "removed_pixels"],
            attributes={
                "long_name": f"DEM corrected {coord} for removed pixels",
                "standard_name": standard_name,
                "units": units,
                "valid_min": -valid,
                "valid_max": valid,
                "fill_value": -2147483648,
                "scale_factor": 1e-06,
                "dtype": "<i4",
            },
        )
    orphans.create_array(
        "altitude",
        data=rng.integers(0, 500, (rows, removed)).astype("int16"),
        chunks=orphan_chunks,
        fill_value=0,
        compressors=compressor,
        dimension_names=["rows", "removed_pixels"],
        attributes={
            "long_name": "altitude above reference ellipsoid for removed pixels",
            "standard_name": "altitude",
            "units": "m",
            "valid_min": -1000,
            "valid_max": 9000,
            "fill_value": -32768,
            "dtype": "<i2",
        },
    )

    zarr.consolidate_metadata(path)
    return path


if __name__ == "__main__":
    create_geozarr_fixture("tests/fixtures/eopf_geozarr/optimized_pyramid.zarr")

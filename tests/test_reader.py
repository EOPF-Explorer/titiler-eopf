"""test titiler-eopf reader"""

import numpy
import pytest
import xarray
from rio_tiler.errors import ExpressionMixingWarning, InvalidExpression

from titiler.core.errors import BadRequestError
from titiler.eopf.reader import (
    GeoZarrReader,
    InvalidGeoZarrStore,
    MissingVariables,
    _arrange_dims,
    _select_item_time,
    buffer_grid,
)


def test_open(geozarr_dataset):
    """test GeoZarrReader open."""
    with GeoZarrReader(geozarr_dataset) as src:
        assert src.input == geozarr_dataset
        assert isinstance(src.datatree, xarray.DataTree)

        assert src.groups == ["/measurements/reflectance"]
        assert src.variables == [
            "/measurements/reflectance:b02",
            "/measurements/reflectance:b03",
            "/measurements/reflectance:b04",
            "/measurements/reflectance:b05",
            "/measurements/reflectance:b06",
            "/measurements/reflectance:b07",
            "/measurements/reflectance:b08",
            "/measurements/reflectance:b11",
            "/measurements/reflectance:b12",
            "/measurements/reflectance:b8a",
        ]

        # We don't have the shape the whole dataset
        assert not src.height
        assert not src.width
        assert not src.transform

        # Default zooms to TMS zooms
        assert src.minzoom == 0
        assert src.maxzoom == 24

        # Because we don't have top-level (dataTree) metadata
        # we compute the min/max bounds for each groups
        assert src.crs == "EPSG:4326"
        assert src.bounds


def test_zooms_for_group(geozarr_dataset):
    """test GeoZarrReader min/max zoom."""
    with GeoZarrReader(geozarr_dataset) as src:
        # Default zooms to TMS zooms
        assert src.minzoom == 0
        assert src.maxzoom == 24

        assert src.get_minzoom("/measurements/reflectance") == 10
        assert src.get_maxzoom("/measurements/reflectance") == 14


def test_info(geozarr_dataset):
    """test info method."""
    with GeoZarrReader(geozarr_dataset) as src:
        # Default to all variables
        info = src.info()
        assert src.variables == list(info)

        info = src.info(variables=["/measurements/reflectance:b02"])
        info_b02 = info["/measurements/reflectance:b02"]
        assert info_b02.crs == "http://www.opengis.net/def/crs/EPSG/0/32633"
        assert info_b02.band_descriptions == [("b1", "b02")]
        assert info_b02.width == 1000
        assert info_b02.height == 1000
        assert info_b02.variable == "b02"
        assert info_b02.group == "/measurements/reflectance"


def test_tile(geozarr_dataset):
    """test tile method."""
    with GeoZarrReader(geozarr_dataset) as src:
        bounds = src.bounds
        lon, lat = (bounds[0] + bounds[2]) / 2, (bounds[1] + bounds[3]) / 2

        tile = src.tms.tile(lon, lat, 10)

        img = src.tile(*tile, variables=["/measurements/reflectance:b02"])
        assert img.band_names == ["b1"]
        assert img.band_descriptions == ["/measurements/reflectance:b02"]
        assert img.data.shape == (1, 256, 256)

        img = src.tile(
            *tile,
            variables=[
                "/measurements/reflectance:b02",
                "/measurements/reflectance:b03",
            ],
        )
        assert img.band_names == ["b1", "b2"]
        assert img.band_descriptions == [
            "/measurements/reflectance:b02",
            "/measurements/reflectance:b03",
        ]
        assert img.data.shape == (2, 256, 256)

        img_expr = src.tile(
            *tile,
            expression="/measurements/reflectance:b02+/measurements/reflectance:b03",
        )
        assert img_expr.band_names == ["b1"]
        assert img_expr.band_descriptions == [
            "/measurements/reflectance:b02+/measurements/reflectance:b03"
        ]
        assert img_expr.data.shape == (1, 256, 256)
        numpy.testing.assert_equal(
            img_expr.data, numpy.ma.sum(img.data, axis=0, keepdims=True)
        )

        img_expr = src.tile(
            *tile,
            expression="/measurements/reflectance:b02+/measurements/reflectance:b03;/measurements/reflectance:b03",
        )
        assert img_expr.band_names == ["b1", "b2"]
        assert img_expr.band_descriptions == [
            "/measurements/reflectance:b02+/measurements/reflectance:b03",
            "/measurements/reflectance:b03",
        ]
        assert img_expr.data.shape == (2, 256, 256)
        numpy.testing.assert_equal(
            img_expr.data[0], numpy.ma.sum(img.data, axis=0, keepdims=True)[0]
        )

        with pytest.warns(ExpressionMixingWarning):
            img = src.tile(
                *tile,
                variables=["/measurements/reflectance:b02"],
                expression="/measurements/reflectance:b02+/measurements/reflectance:b03",
            )
            assert img.band_descriptions == [
                "/measurements/reflectance:b02+/measurements/reflectance:b03"
            ]
            assert img.data.shape == (1, 256, 256)

        with pytest.raises(MissingVariables):
            src.tile(*tile)


def test_point(geozarr_dataset):
    """test point method."""
    with GeoZarrReader(geozarr_dataset) as src:
        bounds = src.bounds
        lon, lat = (bounds[0] + bounds[2]) / 2, (bounds[1] + bounds[3]) / 2
        pt = src.point(lon, lat, variables=["/measurements/reflectance:b02"])
        assert pt.band_names == ["b1"]
        assert pt.band_descriptions == ["/measurements/reflectance:b02"]
        assert pt.data.shape == (1,)

        pt = src.point(
            lon,
            lat,
            variables=[
                "/measurements/reflectance:b02",
                "/measurements/reflectance:b03",
            ],
        )
        assert pt.band_names == ["b1", "b2"]
        assert pt.band_descriptions == [
            "/measurements/reflectance:b02",
            "/measurements/reflectance:b03",
        ]
        assert pt.data.shape == (2,)

        pt_expr = src.point(
            lon,
            lat,
            expression="/measurements/reflectance:b02+/measurements/reflectance:b03",
        )
        assert pt_expr.band_names == ["b1"]
        assert pt_expr.band_descriptions == [
            "/measurements/reflectance:b02+/measurements/reflectance:b03"
        ]
        assert pt_expr.data.shape == (1,)
        assert pt_expr.data == pt.data[0] + pt.data[1]

        with pytest.warns(ExpressionMixingWarning):
            pt = src.point(
                lon,
                lat,
                variables=["/measurements/reflectance:b02"],
                expression="/measurements/reflectance:b02+/measurements/reflectance:b03",
            )
            assert pt.band_descriptions == [
                "/measurements/reflectance:b02+/measurements/reflectance:b03"
            ]
            assert pt.data.shape == (1,)

        with pytest.raises(MissingVariables):
            src.point(lon, lat)


def test_statistics(geozarr_dataset):
    """test statistics method."""
    with GeoZarrReader(geozarr_dataset) as src:
        with pytest.raises(NotImplementedError):
            src.statistics(variables=["/measurements/reflectance:b02"])


def test_preview(geozarr_dataset):
    """test preview method."""
    with GeoZarrReader(geozarr_dataset) as src:
        img = src.preview(variables=["/measurements/reflectance:b02"], max_size=128)
        assert img.array.shape == (1, 128, 128)

        img = src.preview(
            variables=["/measurements/reflectance:b02"],
            max_size=128,
            dst_crs="epsg:4326",
        )
        assert img.array.shape == (1, 102, 128)


@pytest.mark.parametrize("buffer,extra", [(0.5, 1), (1, 2), (2, 4)])
def test_buffer_grid(buffer, extra):
    """The grid grows by 2 * buffer pixels; the pixel size does not change."""
    bbox, width, height = buffer_grid((0.0, 0.0, 256.0, 128.0), 256, 128, buffer)
    assert (width, height) == (256 + extra, 128 + extra)
    assert bbox == (-extra / 2, -extra / 2, 256 + extra / 2, 128 + extra / 2)


def test_part_buffer(geozarr_dataset):
    """`buffer` adds pixels on each side, as rio-tiler does (openEO
    `tile_buffer`). `GeoArrayReader.part` does not apply it."""
    with GeoZarrReader(geozarr_dataset) as src:
        bounds = src.bounds
        lon, lat = (bounds[0] + bounds[2]) / 2, (bounds[1] + bounds[3]) / 2
        # A tile inside the data: at the data edge, GDAL's warp uses another
        # source window, which changes some nearest-neighbour picks.
        bbox = src.tms.xy_bounds(*src.tms.tile(lon, lat, 13))
        options = {
            "bounds_crs": "epsg:3857",
            "dst_crs": "epsg:3857",
            "variables": ["/measurements/reflectance:b02"],
            "width": 64,
            "height": 64,
        }
        img = src.part(bbox, **options)
        buffered = src.part(bbox, buffer=1, **options)

    assert (buffered.width, buffered.height) == (66, 66)
    px = (bbox[2] - bbox[0]) / 64
    numpy.testing.assert_allclose(
        buffered.bounds,
        (bbox[0] - px, bbox[1] - px, bbox[2] + px, bbox[3] + px),
    )
    # The same pixel centres: the inner pixels are the unbuffered read.
    numpy.testing.assert_array_equal(buffered.array[:, 1:-1, 1:-1], img.array)


def test_part(geozarr_dataset):
    """test part method."""
    with GeoZarrReader(geozarr_dataset) as src:
        bounds = src.bounds
        lon, lat = (bounds[0] + bounds[2]) / 2, (bounds[1] + bounds[3]) / 2
        tile = src.tms.tile(lon, lat, 11)
        bbox = src.tms.xy_bounds(*tile)

        img = src.part(
            bbox,
            bounds_crs="epsg:3857",
            dst_crs="epsg:3857",
            variables=["/measurements/reflectance:b02"],
            width=256,
            height=256,
        )

        img_tile = src.tile(
            tile.x,
            tile.y,
            tile.z,
            variables=["/measurements/reflectance:b02"],
        )
        numpy.testing.assert_array_equal(img.array, img_tile.array)


def test_part_falls_back_to_a_scale_that_has_the_band(geozarr_dataset):
    """`get_multiscale_level` must only pick among scales that actually carry
    the requested variable (regression).

    The `geozarr_dataset` (v1) fixture stores 10m-native bands
    (b02/b03/b04/b08) at the r10m level only; b05 first appears at r20m. A
    high-zoom request for b05 computes a target resolution close to 10m --
    picking a level by resolution proximity alone (ignoring which levels
    even have the variable) selects r10m and raises a raw `KeyError` from
    the datatree (`tree[scale][variable]`) instead of falling back to r20m,
    the next level that actually has it.
    """
    with GeoZarrReader(geozarr_dataset) as src:
        bounds = src.bounds
        lon, lat = (bounds[0] + bounds[2]) / 2, (bounds[1] + bounds[3]) / 2
        tile = src.tms.tile(lon, lat, 14)
        bbox = src.tms.xy_bounds(*tile)

        img = src.part(
            bbox,
            bounds_crs="epsg:3857",
            dst_crs="epsg:3857",
            variables=["/measurements/reflectance:b05"],
            width=256,
            height=256,
        )
        assert img.array.shape == (1, 256, 256)


def test_feature(geozarr_dataset):
    """test feature method."""
    with GeoZarrReader(geozarr_dataset) as src:
        bounds = src.bounds
        lon, lat = (bounds[0] + bounds[2]) / 2, (bounds[1] + bounds[3]) / 2
        xmin, ymin, xmax, ymax = src.tms.bounds(*src.tms.tile(lon, lat, 11))

        feat = {
            "type": "Polygon",
            "coordinates": [
                [(xmin, ymin), (xmax, ymin), (xmax, ymax), (xmin, ymax), (xmin, ymin)]
            ],
        }

        img = src.feature(feat, variables=["/measurements/reflectance:b02"])
        assert img.assets == [geozarr_dataset]


def test_3d_geozarr(geozarr_3d_dataset):
    """"""
    with GeoZarrReader(geozarr_3d_dataset) as src:
        assert src.groups == ["/measurements/reflectance"]
        assert src.variables == [
            "/measurements/reflectance:b02",
            "/measurements/reflectance:b03",
            "/measurements/reflectance:b04",
            "/measurements/reflectance:b05",
            "/measurements/reflectance:b06",
            "/measurements/reflectance:b07",
            "/measurements/reflectance:b08",
            "/measurements/reflectance:b11",
            "/measurements/reflectance:b12",
            "/measurements/reflectance:b8a",
        ]

        # Info
        info = src.info(variables=["/measurements/reflectance:b02"])
        v_info = info["/measurements/reflectance:b02"]
        assert len(v_info.band_descriptions) == 2
        assert v_info.band_descriptions[0][0] == "b1"
        assert v_info.band_descriptions[0][1] == "2022-01-01T00:00:00.000000000"
        assert v_info.name == "b02"
        assert "time" in v_info.dimensions
        assert v_info.count == 2

        info = src.info(
            variables=["/measurements/reflectance:b02"],
            sel=["time=2022-01-02T00:00:00.000000000"],
        )
        v_info = info["/measurements/reflectance:b02"]
        assert len(v_info.band_descriptions) == 1
        assert v_info.band_descriptions[0][0] == "b1"
        assert v_info.band_descriptions[0][1] == "2022-01-02T00:00:00.000000000"
        assert v_info.name == "b02"
        assert "time" not in v_info.dimensions
        assert v_info.count == 1

        info = src.info(
            variables=["/measurements/reflectance:b02"],
            sel=["time=nearest::2022-01-03T00:00:00.000000000"],
        )
        v_info = info["/measurements/reflectance:b02"]
        assert len(v_info.band_descriptions) == 1
        assert v_info.band_descriptions[0][0] == "b1"
        assert v_info.band_descriptions[0][1] == "2022-01-02T00:00:00.000000000"
        assert v_info.name == "b02"
        assert "time" not in v_info.dimensions
        assert v_info.count == 1

        # Preview
        img = src.preview(
            variables=["/measurements/reflectance:b02"],
        )
        assert img.band_descriptions == [
            "/measurements/reflectance:b02|2022-01-01T00:00:00.000000000",
            "/measurements/reflectance:b02|2022-01-02T00:00:00.000000000",
        ]

        img = src.preview(
            variables=[
                "/measurements/reflectance:b02",
                "/measurements/reflectance:b03",
            ],
        )
        assert img.band_descriptions == [
            "/measurements/reflectance:b02|2022-01-01T00:00:00.000000000",
            "/measurements/reflectance:b02|2022-01-02T00:00:00.000000000",
            "/measurements/reflectance:b03|2022-01-01T00:00:00.000000000",
            "/measurements/reflectance:b03|2022-01-02T00:00:00.000000000",
        ]

        img = src.preview(
            variables=[
                "/measurements/reflectance:b02",
                "/measurements/reflectance:b03",
            ],
            sel=["time=nearest::2022-01-03T00:00:00.000000000"],
        )
        assert img.band_descriptions == [
            "/measurements/reflectance:b02|2022-01-02T00:00:00.000000000",
            "/measurements/reflectance:b03|2022-01-02T00:00:00.000000000",
        ]

        # Cannot use expression with multi-bands variables
        with pytest.raises(
            InvalidExpression, match="Can't use `expression` for multidim dataset"
        ):
            _ = src.preview(
                expression="/measurements/reflectance:b02+/measurements/reflectance:b03",
            )

        img = src.preview(
            expression="/measurements/reflectance:b02+/measurements/reflectance:b03",
            sel=["time=nearest::2022-01-03T00:00:00.000000000"],
        )
        assert img.band_descriptions == [
            "/measurements/reflectance:b02+/measurements/reflectance:b03"
        ]

        # Point
        bounds = src.get_geographic_bounds("EPSG:4326")
        lon, lat = (bounds[0] + bounds[2]) / 2, (bounds[1] + bounds[3]) / 2

        pt = src.point(
            lon,
            lat,
            coord_crs="epsg:4326",
            variables=["/measurements/reflectance:b02"],
        )
        assert pt.band_descriptions == [
            "/measurements/reflectance:b02|2022-01-01T00:00:00.000000000",
            "/measurements/reflectance:b02|2022-01-02T00:00:00.000000000",
        ]

        pt = src.point(
            lon,
            lat,
            coord_crs="epsg:4326",
            variables=[
                "/measurements/reflectance:b02",
                "/measurements/reflectance:b03",
            ],
        )
        assert pt.band_descriptions == [
            "/measurements/reflectance:b02|2022-01-01T00:00:00.000000000",
            "/measurements/reflectance:b02|2022-01-02T00:00:00.000000000",
            "/measurements/reflectance:b03|2022-01-01T00:00:00.000000000",
            "/measurements/reflectance:b03|2022-01-02T00:00:00.000000000",
        ]

        pt = src.point(
            lon,
            lat,
            coord_crs="epsg:4326",
            variables=[
                "/measurements/reflectance:b02",
                "/measurements/reflectance:b03",
            ],
            sel=["time=nearest::2022-01-03T00:00:00.000000000"],
        )
        assert pt.band_descriptions == [
            "/measurements/reflectance:b02|2022-01-02T00:00:00.000000000",
            "/measurements/reflectance:b03|2022-01-02T00:00:00.000000000",
        ]

        # Cannot use expression with multi-bands variables
        with pytest.raises(
            InvalidExpression, match="Can't use `expression` for multidim dataset"
        ):
            _ = src.point(
                lon,
                lat,
                coord_crs="epsg:4326",
                expression="/measurements/reflectance:b02+/measurements/reflectance:b03",
            )

        pt = src.point(
            lon,
            lat,
            coord_crs="epsg:4326",
            expression="/measurements/reflectance:b02+/measurements/reflectance:b03",
            sel=["time=nearest::2022-01-03T00:00:00.000000000"],
        )
        assert pt.band_descriptions == [
            "/measurements/reflectance:b02+/measurements/reflectance:b03"
        ]

        # Tile
        tile = src.tms.tile(lon, lat, 10)

        img = src.tile(
            *tile,
            variables=["/measurements/reflectance:b02"],
        )
        assert img.band_descriptions == [
            "/measurements/reflectance:b02|2022-01-01T00:00:00.000000000",
            "/measurements/reflectance:b02|2022-01-02T00:00:00.000000000",
        ]

        img = src.tile(
            *tile,
            variables=[
                "/measurements/reflectance:b02",
                "/measurements/reflectance:b03",
            ],
        )
        assert img.band_descriptions == [
            "/measurements/reflectance:b02|2022-01-01T00:00:00.000000000",
            "/measurements/reflectance:b02|2022-01-02T00:00:00.000000000",
            "/measurements/reflectance:b03|2022-01-01T00:00:00.000000000",
            "/measurements/reflectance:b03|2022-01-02T00:00:00.000000000",
        ]

        img = src.tile(
            *tile,
            variables=[
                "/measurements/reflectance:b02",
                "/measurements/reflectance:b03",
            ],
            sel=["time=nearest::2022-01-03T00:00:00.000000000"],
        )
        assert img.band_descriptions == [
            "/measurements/reflectance:b02|2022-01-02T00:00:00.000000000",
            "/measurements/reflectance:b03|2022-01-02T00:00:00.000000000",
        ]

        # Cannot use expression with multi-bands variables
        with pytest.raises(
            InvalidExpression, match="Can't use `expression` for multidim dataset"
        ):
            _ = src.tile(
                *tile,
                expression="/measurements/reflectance:b02+/measurements/reflectance:b03",
            )

        img = src.tile(
            *tile,
            expression="/measurements/reflectance:b02+/measurements/reflectance:b03",
            sel=["time=nearest::2022-01-03T00:00:00.000000000"],
        )
        assert img.band_descriptions == [
            "/measurements/reflectance:b02+/measurements/reflectance:b03"
        ]

        # Part
        bbox = src.tms.xy_bounds(*tile)
        img = src.part(
            bbox,
            bounds_crs="epsg:3857",
            variables=["/measurements/reflectance:b02"],
        )
        assert img.band_descriptions == [
            "/measurements/reflectance:b02|2022-01-01T00:00:00.000000000",
            "/measurements/reflectance:b02|2022-01-02T00:00:00.000000000",
        ]

        img = src.part(
            bbox,
            bounds_crs="epsg:3857",
            variables=[
                "/measurements/reflectance:b02",
                "/measurements/reflectance:b03",
            ],
        )
        assert img.band_descriptions == [
            "/measurements/reflectance:b02|2022-01-01T00:00:00.000000000",
            "/measurements/reflectance:b02|2022-01-02T00:00:00.000000000",
            "/measurements/reflectance:b03|2022-01-01T00:00:00.000000000",
            "/measurements/reflectance:b03|2022-01-02T00:00:00.000000000",
        ]

        img = src.part(
            bbox,
            bounds_crs="epsg:3857",
            variables=[
                "/measurements/reflectance:b02",
                "/measurements/reflectance:b03",
            ],
            sel=["time=nearest::2022-01-03T00:00:00.000000000"],
        )
        assert img.band_descriptions == [
            "/measurements/reflectance:b02|2022-01-02T00:00:00.000000000",
            "/measurements/reflectance:b03|2022-01-02T00:00:00.000000000",
        ]

        # Cannot use expression with multi-bands variables
        with pytest.raises(
            InvalidExpression, match="Can't use `expression` for multidim dataset"
        ):
            _ = src.part(
                bbox,
                bounds_crs="epsg:3857",
                expression="/measurements/reflectance:b02+/measurements/reflectance:b03",
            )

        img = src.part(
            bbox,
            bounds_crs="epsg:3857",
            expression="/measurements/reflectance:b02+/measurements/reflectance:b03",
            sel=["time=nearest::2022-01-03T00:00:00.000000000"],
        )
        assert img.band_descriptions == [
            "/measurements/reflectance:b02+/measurements/reflectance:b03"
        ]

        # Feature
        west, south, east, north = bbox
        feature = {
            "type": "Polygon",
            "coordinates": [
                [
                    [west, south],
                    [west, north],
                    [east, north],
                    [east, south],
                    [west, south],
                ]
            ],
        }

        img = src.feature(
            feature,
            shape_crs="epsg:3857",
            variables=["/measurements/reflectance:b02"],
        )
        assert img.band_descriptions == [
            "/measurements/reflectance:b02|2022-01-01T00:00:00.000000000",
            "/measurements/reflectance:b02|2022-01-02T00:00:00.000000000",
        ]

        img = src.feature(
            feature,
            shape_crs="epsg:3857",
            variables=[
                "/measurements/reflectance:b02",
                "/measurements/reflectance:b03",
            ],
        )
        assert img.band_descriptions == [
            "/measurements/reflectance:b02|2022-01-01T00:00:00.000000000",
            "/measurements/reflectance:b02|2022-01-02T00:00:00.000000000",
            "/measurements/reflectance:b03|2022-01-01T00:00:00.000000000",
            "/measurements/reflectance:b03|2022-01-02T00:00:00.000000000",
        ]

        img = src.feature(
            feature,
            shape_crs="epsg:3857",
            variables=[
                "/measurements/reflectance:b02",
                "/measurements/reflectance:b03",
            ],
            sel=["time=nearest::2022-01-03T00:00:00.000000000"],
        )
        assert img.band_descriptions == [
            "/measurements/reflectance:b02|2022-01-02T00:00:00.000000000",
            "/measurements/reflectance:b03|2022-01-02T00:00:00.000000000",
        ]

        # Cannot use expression with multi-bands variables
        with pytest.raises(
            InvalidExpression, match="Can't use `expression` for multidim dataset"
        ):
            _ = src.feature(
                feature,
                shape_crs="epsg:3857",
                expression="/measurements/reflectance:b02+/measurements/reflectance:b03",
            )

        img = src.feature(
            feature,
            shape_crs="epsg:3857",
            expression="/measurements/reflectance:b02+/measurements/reflectance:b03",
            sel=["time=nearest::2022-01-03T00:00:00.000000000"],
        )
        assert img.band_descriptions == [
            "/measurements/reflectance:b02+/measurements/reflectance:b03"
        ]


def test_scale_offset(geozarr_so):
    """test preview method."""
    with GeoZarrReader(geozarr_so) as src:
        img = src.preview(variables=["dataset"], max_size=128)
        assert img.array.shape == (2, 64, 128)
        assert img.array.dtype == numpy.float32
        assert img.array.mask[0, 0, 0]


def test_sel_datetime_happy_path(geozarr_3d_dataset):
    """A datetime64 time axis selects by an ISO datetime string (regression)."""
    with GeoZarrReader(geozarr_3d_dataset) as src:
        da = src._get_variable(
            "/measurements/reflectance",
            "b02",
            sel=["time=2022-01-02T00:00:00.000000000"],
        )
        assert "time" not in da.dims


@pytest.mark.filterwarnings("error:no explicit representation of timezones")
@pytest.mark.parametrize(
    "value",
    [
        "1641081600000000000",  # nanoseconds since the epoch
        "nearest::1641081600000000001",
        "2022-01-02T00:00:00.000000000Z",
    ],
)
def test_sel_datetime_epoch_ns_and_utc(geozarr_3d_dataset, value):
    """Epoch nanoseconds and a trailing `Z` select the right time slice."""
    with GeoZarrReader(geozarr_3d_dataset) as src:
        da = src._get_variable(
            "/measurements/reflectance", "b02", sel=[f"time={value}"]
        )
        assert _time_of(da) == "2022-01-02"


def test_sel_datetime_year(geozarr_3d_dataset):
    """Four digits are a year, not nanoseconds."""
    with GeoZarrReader(geozarr_3d_dataset) as src:
        da = src._get_variable("/measurements/reflectance", "b02", sel=["time=2022"])
        assert _time_of(da) == "2022-01-01"


@pytest.mark.parametrize(
    "value",
    [
        "20220102",  # compact date
        "1641081600",  # seconds since the epoch
        "1641081600000000",  # microseconds since the epoch
        "100000000000000000000",  # doesn't fit in 64 bits
    ],
)
def test_sel_datetime_bad_digits(geozarr_3d_dataset, value):
    """Digits that are neither a year nor epoch nanoseconds are a bad request."""
    with GeoZarrReader(geozarr_3d_dataset) as src:
        with pytest.raises(BadRequestError):
            src._get_variable(
                "/measurements/reflectance", "b02", sel=[f"time=nearest::{value}"]
            )


def test_sel_on_int64_axis_raises_bad_request(geozarr_3d_dataset):
    """A datetime `sel` against a (stale) int64 time axis degrades to 4xx, not 500."""

    def _cast_time_to_int64(ds: xarray.Dataset) -> xarray.Dataset:
        if "time" in ds.coords:
            return ds.assign_coords(time=ds["time"].astype("int64"))
        return ds

    src = GeoZarrReader(geozarr_3d_dataset)
    # Simulate a legacy/stale store whose `time` axis is int64, not datetime64.
    src.datatree = src.datatree.map_over_datasets(_cast_time_to_int64)

    with pytest.raises(BadRequestError):
        src._get_variable(
            "/measurements/reflectance",
            "b02",
            sel=["time=2022-01-02T00:00:00.000000000"],
        )


def _time_of(da: xarray.DataArray) -> str:
    return numpy.datetime_as_string(da["time"].values, unit="D")


def test_item_datetime_selects_the_item_time_slice(geozarr_3d_dataset):
    """One STAC item per acquisition of a time-stacked store: the reader
    reads the slice of the item datetime, not every slice."""
    with GeoZarrReader(geozarr_3d_dataset, item_datetime="2022-01-02T00:00:00") as src:
        da = src._get_variable("/measurements/reflectance", "b02")
        assert "time" not in da.dims
        assert _time_of(da) == "2022-01-02"

        info = src.info(variables=["/measurements/reflectance:b02"])
        assert info["/measurements/reflectance:b02"].count == 1


def test_item_datetime_explicit_sel_wins(geozarr_3d_dataset):
    """A `sel` on `time` in the request is used, not the item datetime."""
    with GeoZarrReader(geozarr_3d_dataset, item_datetime="2022-01-02T00:00:00") as src:
        da = src._get_variable(
            "/measurements/reflectance", "b02", sel=["time=2022-01-01T00:00:00"]
        )
        assert _time_of(da) == "2022-01-01"


def test_item_datetime_too_far_raises_bad_request(geozarr_3d_dataset):
    """No slice within `ITEM_TIME_TOLERANCE`: an error, not another date."""
    with GeoZarrReader(geozarr_3d_dataset, item_datetime="2022-01-05T00:00:00") as src:
        with pytest.raises(BadRequestError, match="No time slice"):
            src._get_variable("/measurements/reflectance", "b02")


def test_item_datetime_without_time_dimension(geozarr_dataset):
    """A store with no `time` dimension (Sentinel-2) reads as before."""
    with GeoZarrReader(geozarr_dataset, item_datetime="2022-01-02T00:00:00") as src:
        da = src._get_variable("/measurements/reflectance", "b02")
        assert da.ndim == 2


def test_select_item_time_unsorted_axis():
    """The `time` axis of an appended store is not always sorted (the
    Sentinel-1 RTC stores are not): `sel(method="nearest")` would fail."""
    times = numpy.array(
        [
            "2021-09-10T07:10:38",
            "2021-10-04T07:10:39",
            "2021-12-03T07:10:38",
            "2021-11-09T07:10:38",
        ],
        dtype="datetime64[ns]",
    )
    da = xarray.DataArray(
        numpy.arange(4 * 2 * 2, dtype="float32").reshape(4, 2, 2),
        dims=("time", "y", "x"),
        coords={"time": times},
    )
    out = _select_item_time(da, "2021-11-09T07:10:38")
    assert out.values[0, 0] == 12  # the 4th slice
    out = _select_item_time(da, "2021-10-04T07:10:38")  # 1 s from the slice
    assert out.values[0, 0] == 4


def test_root_group(geozarr_dataset):
    """test GeoZarrReader open."""
    with GeoZarrReader(f"{geozarr_dataset}/measurements/reflectance") as src:
        assert isinstance(src.datatree, xarray.DataTree)
        assert src.groups == ["/"]
        assert src.variables == [
            "b02",
            "b03",
            "b04",
            "b05",
            "b06",
            "b07",
            "b08",
            "b11",
            "b12",
            "b8a",
        ]

        assert src.crs == "EPSG:32633"

        # We don't have the shape the whole dataset
        assert not src.height
        assert not src.width
        assert not src.transform

        # If the root group has spatial information
        # we can derive min/max zooms
        assert src.minzoom == 10
        assert src.maxzoom == 14

        img = src.preview(variables=["b02"], max_size=128)

        bounds = src.get_geographic_bounds(crs="EPSG:4326")
        lon, lat = (bounds[0] + bounds[2]) / 2, (bounds[1] + bounds[3]) / 2
        tile = src.tms.tile(lon, lat, 10)

        img = src.tile(*tile, variables=["b02"])
        assert img.band_names == ["b1"]
        assert img.band_descriptions == ["b02"]
        assert img.data.shape == (1, 256, 256)

        img = src.tile(*tile, expression="b02+b03")
        assert img.band_names == ["b1"]
        assert img.band_descriptions == ["b02+b03"]
        assert img.data.shape == (1, 256, 256)


def test_sub_group(geozarr_dataset):
    """test GeoZarrReader open."""
    with GeoZarrReader(f"{geozarr_dataset}/measurements") as src:
        assert isinstance(src.datatree, xarray.DataTree)
        assert src.groups == ["/reflectance"]
        assert src.variables == [
            "/reflectance:b02",
            "/reflectance:b03",
            "/reflectance:b04",
            "/reflectance:b05",
            "/reflectance:b06",
            "/reflectance:b07",
            "/reflectance:b08",
            "/reflectance:b11",
            "/reflectance:b12",
            "/reflectance:b8a",
        ]

        info = src.info(variables=["/reflectance:b02"])
        assert info["/reflectance:b02"].variable == "b02"
        assert info["/reflectance:b02"].group == "/reflectance"

        # We don't have the shape the whole dataset
        assert not src.height
        assert not src.width
        assert not src.transform

        assert src.minzoom == 0
        assert src.maxzoom == 24
        assert src.crs == "EPSG:4326"

        img = src.preview(variables=["/reflectance:b02"], max_size=128)

        bounds = src.get_geographic_bounds(crs="EPSG:4326")
        lon, lat = (bounds[0] + bounds[2]) / 2, (bounds[1] + bounds[3]) / 2
        tile = src.tms.tile(lon, lat, 10)

        img = src.tile(*tile, variables=["/reflectance:b02"])
        assert img.band_names == ["b1"]
        assert img.band_descriptions == ["/reflectance:b02"]
        assert img.data.shape == (1, 256, 256)

        img = src.tile(*tile, expression="/reflectance:b02+/reflectance:b03")
        assert img.band_names == ["b1"]
        assert img.band_descriptions == ["/reflectance:b02+/reflectance:b03"]
        assert img.data.shape == (1, 256, 256)


def test_array(geozarr_dataset):
    """Test GeoZarrReader raises InvalidGeoZarrStore for a Zarr array path."""
    with pytest.raises(InvalidGeoZarrStore):
        with GeoZarrReader(
            input=f"{geozarr_dataset}/measurements/reflectance/r10m/b02"
        ):
            pass


def test_s3_olci_sensor_grid(s3_olci_dataset):
    """Sentinel-3 OLCI on the sensor grid: `rows`/`columns` dimensions, CRS without EPSG code."""
    variable = "/measurements:oa08_radiance"
    with GeoZarrReader(s3_olci_dataset) as src:
        assert len(src.variables) == 21
        assert variable in src.variables

        # The spatial dimensions are renamed and the CRS is forwarded as WKT2
        da = src._get_variable("/measurements", "oa08_radiance")
        assert da.dims == ("y", "x")
        assert da.shape == (256, 305)
        assert "proj:wkt2" in da.attrs
        assert da.attrs.get("proj:code") is None

        info = src.info(variables=[variable])
        assert list(info) == [variable]
        assert info[variable].width == 305
        assert info[variable].height == 256

        # Egypt: Lake Nasser
        img = src.tile(37, 27, 6, variables=[variable])
        assert img.array.shape == (1, 256, 256)
        assert not img.array.mask.all()

        img = src.preview(variables=[variable], max_size=64)
        assert img.array.shape[0] == 1
        assert max(img.array.shape[1:]) <= 64
        assert not img.array.mask.all()

    # The multiscale group as input: the dataset CRS has no EPSG code
    with GeoZarrReader(f"{s3_olci_dataset}/measurements") as src:
        assert "oa08_radiance" in src.variables
        assert src.crs.to_epsg() is None
        img = src.tile(37, 27, 6, variables=["oa08_radiance"])
        assert img.array.shape == (1, 256, 256)
        assert not img.array.mask.all()


def test_s3_olci_proj_from_multiscale_group(s3_olci_dataset, tmp_path):
    """The CRS comes from the multiscale group when the levels don't declare `proj`."""
    import shutil

    import zarr

    path = str(tmp_path / "s3_olci_no_level_proj.zarr")
    shutil.copytree(s3_olci_dataset, path)
    measurements = zarr.open_group(path, path="measurements", mode="r+")
    expected = measurements.attrs["proj:wkt2"]
    for level in ("r0", "r1", "r2", "r3"):
        attrs = dict(measurements[level].attrs)
        attrs["zarr_conventions"] = [
            c for c in attrs["zarr_conventions"] if c["name"] != "proj"
        ]
        attrs.pop("proj:wkt2")
        measurements[level].attrs.clear()
        measurements[level].attrs.update(attrs)
    zarr.consolidate_metadata(path)

    with GeoZarrReader(path) as src:
        da = src._get_variable("/measurements", "oa08_radiance")
        assert da.attrs["proj:wkt2"] == expected
        img = src.tile(37, 27, 6, variables=["/measurements:oa08_radiance"])
        assert img.array.shape == (1, 256, 256)


@pytest.mark.parametrize(
    "dims,attrs",
    [
        # dimension names of the sensor grid
        (("rows", "columns"), {}),
        (("lat", "lon"), {}),
        # any names, given by the `spatial` convention
        (("northing", "easting"), {"spatial:dimensions": ["northing", "easting"]}),
    ],
)
def test_arrange_dims(dims, attrs):
    """Y/X dimensions are found by name or from `spatial:dimensions`."""
    da = xarray.DataArray(numpy.zeros((2, 3)), dims=dims, attrs=attrs, name="var")
    out = _arrange_dims(da)
    assert out.dims == ("y", "x")
    assert out.shape == (2, 3)


def test_arrange_dims_spatial_dimensions_order():
    """`spatial:dimensions` gives the Y dimension first, whatever the order in the array."""
    da = xarray.DataArray(
        numpy.zeros((2, 3)),
        dims=("across", "along"),
        attrs={"spatial:dimensions": ["along", "across"]},
        name="var",
    )
    out = _arrange_dims(da)
    assert out.dims == ("y", "x")
    assert out.shape == (3, 2)


def test_arrange_dims_unknown():
    """Unknown dimension names raise an error."""
    da = xarray.DataArray(numpy.zeros((2, 3)), dims=("foo", "bar"), name="var")
    with pytest.raises(ValueError, match="Couldn't find X/Y dimensions in var"):
        _arrange_dims(da)

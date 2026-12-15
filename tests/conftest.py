"""titiler.eopf tests configuration."""

import json
import os
import shutil
from threading import Thread
from typing import Any, Generator

import jinja2
import pystac
import pytest
from fakeredis import TcpFakeServer
from rasterio.io import MemoryFile
from starlette.testclient import TestClient

from .create_multiscale_fixture import (
    create_geozarr_fixture,
    create_s3_olci_fixture,
    create_zarr_with_scale_offset,
)

FIXTURES_DIRECTORY = os.path.join(os.path.dirname(__file__), "fixtures")


@pytest.fixture(scope="session")
def redis_host() -> Generator[str, Any, Any]:
    """FakeRedis fixture."""
    server_address = ("127.0.0.1", 6379)  # Use non-standard port to avoid conflicts
    server = TcpFakeServer(server_address, server_type="redis")
    t = Thread(target=server.serve_forever, daemon=True)
    t.start()
    yield server_address[0]
    server.shutdown()
    server.server_close()
    t.join()


@pytest.fixture(
    params=["v1"],
    scope="session",
)
def geozarr(request) -> Generator[tuple[str, str], Any, Any]:
    """Create GeoZarr fixture."""
    version = request.param
    collection_dir = os.path.join(FIXTURES_DIRECTORY, "eopf")
    geozarr = os.path.join(collection_dir, f"geozarr_{version}.zarr")
    create_geozarr_fixture(geozarr, version=version)
    yield ("eopf", f"geozarr_{version}")
    if os.path.exists(collection_dir):
        shutil.rmtree(collection_dir)


@pytest.fixture
def geozarr_dataset(geozarr) -> str:
    """GeoZarr dataset path."""
    collection, item = geozarr
    return os.path.join(FIXTURES_DIRECTORY, collection, f"{item}.zarr")


@pytest.fixture
def geozarr_so() -> Generator[str, Any, Any]:
    """Create GeoZarr with scale offset."""
    collection_dir = os.path.join(FIXTURES_DIRECTORY, "eopf_so")
    geozarr = os.path.join(collection_dir, "geozarr.zarr")
    create_zarr_with_scale_offset(geozarr)
    yield os.path.join(FIXTURES_DIRECTORY, "eopf_so", "geozarr.zarr")
    if os.path.exists(collection_dir):
        shutil.rmtree(collection_dir)


@pytest.fixture
def geozarr_stac(geozarr_dataset) -> pystac.Item:
    """Create GeoZARR STAC Item."""
    env = jinja2.Environment(
        loader=jinja2.ChoiceLoader(
            [
                jinja2.FileSystemLoader(FIXTURES_DIRECTORY),
            ]
        )
    )
    template = env.get_template("item.json")
    rendered = template.render(store_url=f"file://{geozarr_dataset}")
    return pystac.Item.from_dict(json.loads(rendered))


@pytest.fixture
def geozarr_stac_measurements(geozarr_dataset) -> pystac.Item:
    """Create GeoZARR STAC Item."""
    env = jinja2.Environment(
        loader=jinja2.ChoiceLoader(
            [
                jinja2.FileSystemLoader(FIXTURES_DIRECTORY),
            ]
        )
    )
    template = env.get_template("item_measurment.json")
    rendered = template.render(store_url=f"file://{geozarr_dataset}")
    return pystac.Item.from_dict(json.loads(rendered))


@pytest.fixture
def geozarr_stac_array(geozarr_dataset) -> pystac.Item:
    """Create GeoZARR STAC Item with an asset that points to a Zarr array."""
    env = jinja2.Environment(
        loader=jinja2.ChoiceLoader(
            [
                jinja2.FileSystemLoader(FIXTURES_DIRECTORY),
            ]
        )
    )
    template = env.get_template("item_array.json")
    rendered = template.render(store_url=f"file://{geozarr_dataset}")
    return pystac.Item.from_dict(json.loads(rendered))


@pytest.fixture(scope="session")
def s3_olci() -> Generator[tuple[str, str], Any, Any]:
    """Create a reduced Sentinel-3 OLCI L1 EFR GeoZarr fixture (measurements only)."""
    collection_dir = os.path.join(FIXTURES_DIRECTORY, "eopf_s3")
    item = "S3B_OL_1_EFR____20261120T075213_20261120T075513_20261121T084519_0179_127_092_2520_ESA_O_NT_004"
    create_s3_olci_fixture(os.path.join(collection_dir, f"{item}.zarr"))
    yield ("eopf_s3", item)
    if os.path.exists(collection_dir):
        shutil.rmtree(collection_dir)


@pytest.fixture
def s3_olci_dataset(s3_olci) -> str:
    """Sentinel-3 OLCI GeoZarr dataset path."""
    collection, item = s3_olci
    return os.path.join(FIXTURES_DIRECTORY, collection, f"{item}.zarr")


@pytest.fixture
def geozarr_3d() -> Generator[tuple[str, str], Any, Any]:
    """Create GeoZarr v1 with time dimension fixture."""
    collection_dir = os.path.join(FIXTURES_DIRECTORY, "eopf3d")
    geozarr = os.path.join(collection_dir, "geozarr_with_time.zarr")
    create_geozarr_fixture(geozarr, version="v1", with_time=True)
    yield ("eopf3d", "geozarr_with_time")
    if os.path.exists(collection_dir):
        shutil.rmtree(collection_dir)


@pytest.fixture
def geozarr_3d_dataset(geozarr_3d) -> str:
    """GeoZarr dataset path."""
    collection, item = geozarr_3d
    return os.path.join(FIXTURES_DIRECTORY, collection, f"{item}.zarr")


@pytest.fixture
def geozarr_3d_stac(geozarr_3d_dataset) -> pystac.Item:
    """Create GeoZARR STAC Item."""
    env = jinja2.Environment(
        loader=jinja2.ChoiceLoader(
            [
                jinja2.FileSystemLoader(FIXTURES_DIRECTORY),
            ]
        )
    )
    template = env.get_template("item.json")
    rendered = template.render(store_url=f"file://{geozarr_3d_dataset}")
    return pystac.Item.from_dict(json.loads(rendered))


@pytest.fixture(autouse=True)
def set_env(redis_host, monkeypatch) -> Generator[TestClient, Any, Any]:
    """Set env variables for tests"""
    monkeypatch.setenv("AWS_ACCESS_KEY_ID", "jqt")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "rde")
    monkeypatch.setenv("AWS_DEFAULT_REGION", "us-west-2")
    monkeypatch.setenv("AWS_REGION", "us-west-2")
    monkeypatch.delenv("AWS_PROFILE", raising=False)
    monkeypatch.setenv("AWS_CONFIG_FILE", "/tmp/noconfigheere")

    # Redis Cache
    monkeypatch.setenv("TITILER_EOPF_CACHE_HOST", redis_host)
    monkeypatch.setenv("TITILER_EOPF_CACHE_ENABLE", "TRUE")

    # STAC API
    monkeypatch.setenv("TITILER_EOPF_STAC_API_URL", "https://fake.api.io/stac")


@pytest.fixture
def app(set_env) -> Generator[TestClient, Any, Any]:
    """Create App."""
    from titiler.eopf.main import app

    with TestClient(app) as app:
        yield app


def parse_img(content: bytes) -> dict[Any, Any]:
    """Read tile image and return metadata."""
    with MemoryFile(content) as mem:
        with mem.open() as dst:
            return dst.profile


@pytest.fixture(scope="session")
def s3_endpoint() -> Generator[str, Any, Any]:
    """A real S3 endpoint over HTTP: `mock_aws` patches botocore, so sees only boto3."""
    from moto.server import ThreadedMotoServer

    server = ThreadedMotoServer(ip_address="127.0.0.1", port=0, verbose=False)
    server.start()
    host, port = server.get_host_and_port()
    yield f"http://{host}:{port}"
    server.stop()

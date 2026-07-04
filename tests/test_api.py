"""Tests for the FastAPI greeting service."""

import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.fixture
def client() -> TestClient:
    """Create a TestClient for the app factory."""
    return TestClient(create_app())


def test_root_endpoint(client: TestClient) -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"service": "hello-world", "version": "1.0.0"}


def test_health_endpoint(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_get_hello_default(client: TestClient) -> None:
    response = client.get("/hello")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, World!"}


def test_get_hello_with_name(client: TestClient) -> None:
    response = client.get("/hello?name=FastAPI")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, FastAPI!"}


def test_post_hello(client: TestClient) -> None:
    response = client.post("/hello", json={"name": "Python"})
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, Python!"}


def test_post_hello_default(client: TestClient) -> None:
    response = client.post("/hello", json={})
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, World!"}


def test_get_hello_whitespace_name(client: TestClient) -> None:
    response = client.get("/hello?name=%20World%20")
    assert response.status_code == 422
    assert "whitespace" in response.json()["detail"].lower()


def test_post_hello_whitespace_name(client: TestClient) -> None:
    response = client.post("/hello", json={"name": " World "})
    assert response.status_code == 422
    assert "whitespace" in response.json()["detail"].lower()


def test_openapi_schema(client: TestClient) -> None:
    response = client.get("/openapi.json")
    assert response.status_code == 200
    spec = response.json()
    assert spec["info"]["title"] == "Hello World Service"
    assert "/hello" in spec["paths"]

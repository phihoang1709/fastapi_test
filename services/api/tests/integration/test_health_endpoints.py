"""Integration tests for API smoke endpoints."""

from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_healthz() -> None:
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_readyz() -> None:
    response = client.get("/readyz")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["database"] in {"up", "down"}


def test_ping() -> None:
    response = client.get("/api/v1/system/ping")
    assert response.status_code == 200
    assert response.json() == {"message": "pong"}

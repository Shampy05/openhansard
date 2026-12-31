from fastapi.testclient import TestClient

from openhansard.main import app


def test_health_db() -> None:
    with TestClient(app) as client:
        response = client.get("/health/db")

    assert response.json() == {"database": "ok"}

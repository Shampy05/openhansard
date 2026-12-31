from fastapi.testclient import TestClient

from openhansard.main import app


def test_health() -> None:
    # No `with` block, so the lifespan does not run and no database is needed.
    response = TestClient(app).get("/health")

    assert response.json() == {"status": "ok"}

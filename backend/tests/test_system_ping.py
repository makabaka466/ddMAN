from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_system_ping_returns_project_metadata() -> None:
    response = client.get("/api/v1/system/ping")

    assert response.status_code == 200
    payload = response.json()
    assert payload["success"] is True
    assert payload["data"]["module"] == "system"
    assert payload["data"]["status"] == "ready"
    assert payload["data"]["appName"] == "ddMAN Backend"

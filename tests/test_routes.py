from fastapi.testclient import TestClient
from app.main import app
from app.config import settings

client = TestClient(app)

def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json().get("app_name") == settings.app_name
    assert response.json().get("version") == settings.app_version
    assert response.json().get("status") == "ok"


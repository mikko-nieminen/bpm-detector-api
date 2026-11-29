from fastapi.testclient import TestClient
from app.main import app
from app.config import settings
from app.routes import ALLOWED_EXTENSIONS

client = TestClient(app)

def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json().get("app_name") == settings.app_name
    assert response.json().get("version") == settings.app_version
    assert response.json().get("status") == "ok"


def _upload(filename: str, content: bytes = b"audio-bytes"):
    return client.post(
        "/v1/detect",
        files={"file": (filename, content, "application/octet-stream")},
    )

def test_detect_rejects_missing_filename():
    response = _upload("")

    assert response.status_code == 422

def test_detect_rejects_unsupported_extension():
    response = _upload("notes.txt", b"hello")

    assert response.status_code == 400

    allowed = ", ".join(sorted(ALLOWED_EXTENSIONS))
    assert response.json()["detail"] == f"Unsupported file type. Allowed: {allowed}"


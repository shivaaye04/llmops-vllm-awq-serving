from fastapi.testclient import TestClient

from app import config
from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").status_code == 200


def test_cache(monkeypatch):
    monkeypatch.setattr(config, "API_KEY", "testkey")
    headers = {"x-api-key": "testkey"}
    body = {"prompt": "cache test"}
    first = client.post("/generate", json=body, headers=headers)
    second = client.post("/generate", json=body, headers=headers)
    assert first.json()["cached"] is False
    assert second.json()["cached"] is True


def test_wrong_api_key(monkeypatch):
    monkeypatch.setattr(config, "API_KEY", "secret")
    headers = {"x-api-key": "wrong"}
    r = client.post("/generate", json={"prompt": "hi"}, headers=headers)
    assert r.status_code == 401
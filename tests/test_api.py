from fastapi.testclient import TestClient

from app import config
from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_cache():
    body = {"prompt": "cache test", "max_tokens": 16}
    assert client.post("/generate", json=body).json()["cached"] is False
    assert client.post("/generate", json=body).json()["cached"] is True


def test_wrong_api_key(monkeypatch):
    monkeypatch.setattr(config, "API_KEY", "secret")
    r = client.post("/generate", json={"prompt": "hi"}, headers={"x-api-key": "wrong"})
    assert r.status_code == 401
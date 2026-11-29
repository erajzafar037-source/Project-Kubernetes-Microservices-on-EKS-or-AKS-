from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient
from app.main import app
c = TestClient(app)

def test_health(): assert c.get("/healthz").status_code == 200

def test_create_order_ok():
    with patch("app.main.httpx.get", return_value=MagicMock(status_code=200)):
        r = c.post("/orders", json={"user_id": 1, "item": "book", "qty": 2})
    assert r.status_code == 201

def test_create_order_unknown_user():
    with patch("app.main.httpx.get", return_value=MagicMock(status_code=404)):
        assert c.post("/orders", json={"user_id": 9, "item": "x"}).status_code == 400

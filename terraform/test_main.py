from fastapi.testclient import TestClient
from app.main import app
c = TestClient(app)

def test_health(): assert c.get("/healthz").json() == {"status": "ok"}

def test_create_and_get():
    r = c.post("/users", json={"name": "Ada", "email": "ada@example.com"})
    assert r.status_code in (201, 409)
    assert c.get("/users/99999").status_code == 404

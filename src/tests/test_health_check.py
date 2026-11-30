from ..main import app
from fastapi.testclient import TestClient as TestClient

client = TestClient(app)

def test_health_check():
    res = client.get("/")
    data = res.json()
    assert res.status_code == 200
    assert data.get("status") == "healthy"


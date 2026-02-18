from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
    assert client.get("/healthy").status_code == 200
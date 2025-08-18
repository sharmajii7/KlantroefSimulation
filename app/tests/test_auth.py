from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_signup_and_login(client):
    res = client.post("/auth/signup", json={"email": "test@example.com", "password": "password123"})
    assert res.status_code in [201, 409]  # allow conflict if already exists

    login_res = client.post(
        "/auth/login",
        data={"username": "test@example.com", "password": "password123"}
    )
    assert login_res.status_code == 200
    assert "access_token" in login_res.json()

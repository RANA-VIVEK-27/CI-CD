from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to Mini Status API!"


def test_hello():
    response = client.get("/hello")
    assert response.status_code == 200

# def test_greet():
#     response = client.post("/greet", json={"name": "Vivek"})
#     assert response.status_code == 200
#     assert response.json()["message"] == "Hello, Vivek!"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
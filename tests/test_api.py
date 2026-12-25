from fastapi.testclient import TestClient

from src.train import train_model
from app.main import app

train_model()
client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_prediction_returns_model_version():
    response = client.post("/predict", json={"text": "Le service est excellent"})
    assert response.status_code == 200
    assert response.json()["sentiment"] in {"positif", "negatif", "neutre"}
    assert response.json()["model_version"] == "v1"


def test_empty_prediction_is_rejected():
    response = client.post("/predict", json={"text": "   "})
    assert response.status_code == 400
    assert "non vide" in response.json()["detail"]



from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Bienvenue sur l'API Express Delivery Eligibility"


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_predict():
    payload = {
        "hour": 14,
        "day_of_week": 2,
        "weekend": 0,
        "distance_km": 5.2,
        "order_value_eur": 45.0,
        "weight_kg": 2.5,
        "stock_available": 1,
        "preparation_time_min": 10,
        "carrier_capacity": 20,
        "weather": "sunny",
        "delivery_zone": "urban",
        "customer_type": "regular"
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200
    assert response.json()["prediction"] in ["oui", "non"]
    assert 0 <= response.json()["probability"] <= 1


def test_predict_validation_error():
    payload = {
        "hour": 30
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422

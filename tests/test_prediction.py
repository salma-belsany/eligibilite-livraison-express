import pandas as pd

from app.services.prediction import PredictionService


class FakeModel:
    """Modèle fictif pour tester le service sans entraîner un modèle."""

    def __init__(self, probability):
        self.probability = probability
        self.received_dataframe = None

    def predict_proba(self, dataframe):
        self.received_dataframe = dataframe

        return [[1 - self.probability, self.probability]]


def create_service(probability):
    service = PredictionService.__new__(PredictionService)

    service.model = FakeModel(probability)
    service.features = [
        "hour",
        "day_of_week",
        "weekend",
        "distance_km",
        "order_value_eur",
        "weight_kg",
        "stock_available",
        "preparation_time_min",
        "carrier_capacity",
        "weather",
        "delivery_zone",
        "customer_type"
    ]
    service.model_version = "1.0.0"

    return service


def create_input():
    return {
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


def test_prediction_oui():
    service = create_service(0.85)

    result = service.predict(create_input())

    assert result["prediction"] == "oui"
    assert result["probability"] == 0.85
    assert result["model_version"] == "1.0.0"


def test_prediction_non():
    service = create_service(0.30)

    result = service.predict(create_input())

    assert result["prediction"] == "non"
    assert result["probability"] == 0.30


def test_prediction_dataframe_features():
    service = create_service(0.75)

    service.predict(create_input())

    assert list(service.model.received_dataframe.columns) == service.features


def test_prediction_probability_between_zero_and_one():
    service = create_service(0.65)

    result = service.predict(create_input())

    assert 0 <= result["probability"] <= 1

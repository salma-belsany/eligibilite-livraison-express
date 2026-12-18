
import json
from pathlib import Path

import joblib
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]
ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"

MODEL_PATH = ARTIFACTS_DIR / "express_delivery_model.joblib"
FEATURES_PATH = ARTIFACTS_DIR / "features.json"


class PredictionService:

    def __init__(self):
        with open(FEATURES_PATH, "r", encoding="utf-8") as file:
            self.metadata = json.load(file)

        self.model = joblib.load(MODEL_PATH)
        self.features = self.metadata["features"]
        self.model_version = self.metadata["model_version"]

    def predict(self, input_data: dict) -> dict:
        dataframe = pd.DataFrame(
            [input_data],
            columns=self.features
        )

        probability = float(
            self.model.predict_proba(dataframe)[0][1]
        )

        prediction = "oui" if probability >= 0.5 else "non"

        return {
            "model_version": self.model_version,
            "prediction": prediction,
            "probability": probability
        }


prediction_service = PredictionService()

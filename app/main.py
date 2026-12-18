
from fastapi import FastAPI, HTTPException

from app.schemas import PredictionInput, PredictionOutput
from app.services.prediction import prediction_service


app = FastAPI(
    title="Express Delivery Eligibility API",
    description="API de prédiction de l'éligibilité à la livraison express",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Bienvenue sur l'API Express Delivery Eligibility",
        "model_version": prediction_service.model_version
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model_version": prediction_service.model_version
    }


@app.post("/predict", response_model=PredictionOutput)
def predict(data: PredictionInput):
    try:
        result = prediction_service.predict(data.model_dump())
        return result

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors de la prédiction : {str(error)}"
        )

from pydantic import BaseModel, Field

class PredictionInput(BaseModel):
    hour: int = Field(..., ge=0, le=23)
    day_of_week: int = Field(..., ge=0, le=6)
    weekend: int = Field(..., ge=0, le=1)
    distance_km: float = Field(..., ge=0)
    order_value_eur: float = Field(..., ge=0)
    weight_kg: float = Field(..., ge=0)
    stock_available: int = Field(..., ge=0, le=1)
    preparation_time_min: float = Field(..., ge=0)
    carrier_capacity: int = Field(..., ge=0)
    weather: str
    delivery_zone: str
    customer_type: str


class PredictionOutput(BaseModel):
    model_version: str
    prediction: str
    probability: float

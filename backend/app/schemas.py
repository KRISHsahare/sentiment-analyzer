from pydantic import BaseModel, Field
from typing import Optional

class PredictionRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=500)

class PredictionResponse(BaseModel):
    sentiment: str
    confidence: Optional[float]
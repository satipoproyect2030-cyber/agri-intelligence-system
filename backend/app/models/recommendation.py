from pydantic import BaseModel, Field
from typing import List
from enum import Enum


class SeasonEnum(str, Enum):
    verano = "verano"
    invierno = "invierno"
    otono = "otono"
    primavera = "primavera"


class SoilTypeEnum(str, Enum):
    arenoso = "arenoso"
    arcilloso = "arcilloso"
    limoso = "limoso"
    franco = "franco"


class RecommendationRequest(BaseModel):
    lat: float = Field(..., ge=-90, le=90, description="Latitude")
    lon: float = Field(..., ge=-180, le=180, description="Longitude")
    soil_type: SoilTypeEnum
    water_access: bool
    season: SeasonEnum


class RecommendationItem(BaseModel):
    crop: str
    profit_score: float = Field(..., ge=0, le=1)
    risk_score: float = Field(..., ge=0, le=1)
    reason: str


class RecommendationResponse(BaseModel):
    recommendations: List[RecommendationItem]

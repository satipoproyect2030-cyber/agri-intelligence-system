from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.recommendation import RecommendationRequest, RecommendationResponse
from app.services.recommendation_engine import recommend

router = APIRouter()


@router.post("/recommendations", response_model=RecommendationResponse)
def get_recommendations(
    request: RecommendationRequest,
    db: Session = Depends(get_db),
):
    items = recommend(db, request)
    return RecommendationResponse(recommendations=items)

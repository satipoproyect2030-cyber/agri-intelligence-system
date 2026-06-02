from sqlalchemy import func
from sqlalchemy.orm import Session
from app.models.db_models import Crop, Price, Zone
from app.models.recommendation import RecommendationRequest, RecommendationItem

WATER_WEIGHTS = {"bajo": 0.2, "medio": 0.5, "alto": 1.0}


def get_nearest_zone_avg_temp(db: Session, lat: float, lon: float) -> float | None:
    zone = (
        db.query(Zone.avg_temp)
        .order_by(
            func.abs(Zone.lat - lat) + func.abs(Zone.lon - lon)
        )
        .first()
    )
    return zone[0] if zone else None


def recommend(
    db: Session, request: RecommendationRequest
) -> list[RecommendationItem]:
    avg_temp = get_nearest_zone_avg_temp(db, request.lat, request.lon)

    crops = db.query(Crop).all()

    # Step 1: Filter
    candidates = []
    for crop in crops:
        if request.soil_type.value not in crop.soil_types:
            continue
        if not request.water_access and crop.water_required != "bajo":
            continue

        # If we have weather data, filter by temperature
        if avg_temp is not None:
            if not (crop.optimal_temp_min <= avg_temp <= crop.optimal_temp_max):
                continue

        candidates.append(crop)

    if not candidates:
        return []

    # Get prices for the requested season
    season = request.season.value
    crop_prices: dict[int, float] = {}
    prices = db.query(Price).filter(Price.season == season).all()
    for p in prices:
        crop_prices[p.crop_id] = p.avg_price

    # Normalize prices to 0-1
    max_price = max(crop_prices.values()) if crop_prices else 1.0
    min_price = min(crop_prices.values()) if crop_prices else 0.0
    price_range = max_price - min_price if max_price != min_price else 1.0

    # Step 2: Scoring
    scored = []
    for crop in candidates:
        clima_match = 1.0
        if avg_temp is not None:
            temp_range = crop.optimal_temp_max - crop.optimal_temp_min
            if temp_range > 0:
                mid = (crop.optimal_temp_min + crop.optimal_temp_max) / 2
                distance = abs(avg_temp - mid)
                clima_match = max(0.0, 1.0 - distance / temp_range)

        raw_price = crop_prices.get(crop.id, min_price)
        precio = (raw_price - min_price) / price_range if price_range > 0 else 0.5

        agua = WATER_WEIGHTS.get(crop.water_required, 0.5)
        if not request.water_access and crop.water_required == "bajo":
            agua = 1.0

        riesgo = 1.0 - (0.6 * clima_match + 0.4 * agua)

        total_score = 0.4 * clima_match + 0.3 * precio + 0.2 * riesgo + 0.1 * agua

        reasons = []
        if clima_match > 0.7:
            reasons.append("Clima favorable")
        if agua > 0.5:
            reasons.append("Disponibilidad de agua")
        if precio > 0.6:
            reasons.append("Buen precio de mercado")

        reason = ". ".join(reasons) if reasons else "Condiciones aceptables"

        scored.append(
            RecommendationItem(
                crop=crop.name,
                profit_score=round(total_score, 2),
                risk_score=round(riesgo, 2),
                reason=reason,
            )
        )

    # Step 3: Ranking — sort by score descending, top 3
    scored.sort(key=lambda x: x.profit_score, reverse=True)
    return scored[:3]

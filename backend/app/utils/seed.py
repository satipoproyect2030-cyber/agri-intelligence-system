from app.db.database import SessionLocal, engine, Base
from app.models.db_models import Crop, Zone, Price


def seed(force=False):
    if force:
        Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    try:
        if db.query(Crop).first():
            print("Database already seeded. Skipping.")
            return

        crops_data = [
            Crop(name="maiz",    optimal_temp_min=20, optimal_temp_max=30, water_required="medio", soil_types=["franco", "arenoso"]),
            Crop(name="arroz",   optimal_temp_min=25, optimal_temp_max=35, water_required="alto",  soil_types=["arcilloso"]),
            Crop(name="frijol",  optimal_temp_min=18, optimal_temp_max=28, water_required="bajo",  soil_types=["franco", "limoso"]),
            Crop(name="trigo",   optimal_temp_min=15, optimal_temp_max=25, water_required="medio", soil_types=["franco", "arcilloso"]),
            Crop(name="papa",    optimal_temp_min=12, optimal_temp_max=22, water_required="medio", soil_types=["arenoso", "franco"]),
            Crop(name="tomate",  optimal_temp_min=18, optimal_temp_max=28, water_required="alto",  soil_types=["franco", "arenoso"]),
            Crop(name="cebada",  optimal_temp_min=12, optimal_temp_max=24, water_required="bajo",  soil_types=["arenoso", "limoso"]),
            Crop(name="yuca",    optimal_temp_min=22, optimal_temp_max=32, water_required="bajo",  soil_types=["arenoso"]),
        ]
        db.add_all(crops_data)
        db.flush()

        zones_data = [
            Zone(lat=-12.0, lon=-77.0, avg_temp=22, rainfall=50),
            Zone(lat=-16.5, lon=-68.2, avg_temp=16, rainfall=400),
            Zone(lat=-33.5, lon=-58.0, avg_temp=18, rainfall=1000),
            Zone(lat=-2.0,  lon=-78.0, avg_temp=26, rainfall=500),
            Zone(lat=-8.0,  lon=-35.0, avg_temp=25, rainfall=200),
        ]
        db.add_all(zones_data)
        db.flush()

        prices_data = [
            Price(crop_id=1, avg_price=2.50, season="verano"),
            Price(crop_id=1, avg_price=3.00, season="invierno"),
            Price(crop_id=2, avg_price=1.80, season="verano"),
            Price(crop_id=2, avg_price=2.20, season="invierno"),
            Price(crop_id=3, avg_price=1.50, season="verano"),
            Price(crop_id=3, avg_price=2.00, season="invierno"),
            Price(crop_id=4, avg_price=2.80, season="verano"),
            Price(crop_id=4, avg_price=3.50, season="invierno"),
            Price(crop_id=5, avg_price=1.20, season="verano"),
            Price(crop_id=5, avg_price=1.60, season="invierno"),
            Price(crop_id=6, avg_price=2.00, season="verano"),
            Price(crop_id=6, avg_price=2.80, season="invierno"),
            Price(crop_id=7, avg_price=2.20, season="verano"),
            Price(crop_id=7, avg_price=2.70, season="invierno"),
            Price(crop_id=8, avg_price=1.00, season="verano"),
            Price(crop_id=8, avg_price=1.30, season="invierno"),
        ]
        db.add_all(prices_data)
        db.commit()
        print("Seed completed: 8 crops, 5 zones, 16 prices inserted.")

    except Exception as e:
        db.rollback()
        print(f"Seed failed: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    import sys
    seed(force="--force" in sys.argv or "-f" in sys.argv)

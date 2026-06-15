from sqlalchemy import Column, Integer, String, Float, ForeignKey, JSON
from sqlalchemy.orm import relationship
from app.db.database import Base


class Crop(Base):
    __tablename__ = "crops"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    optimal_temp_min = Column(Float, nullable=False)
    optimal_temp_max = Column(Float, nullable=False)
    water_required = Column(String, nullable=False)
    soil_types = Column(JSON, nullable=False)

    prices = relationship("Price", back_populates="crop")


class Zone(Base):
    __tablename__ = "zones"

    id = Column(Integer, primary_key=True, index=True)
    lat = Column(Float, nullable=False)
    lon = Column(Float, nullable=False)
    avg_temp = Column(Float, nullable=False)
    rainfall = Column(Float, nullable=False)


class Price(Base):
    __tablename__ = "prices"

    id = Column(Integer, primary_key=True, index=True)
    crop_id = Column(Integer, ForeignKey("crops.id"), nullable=False)
    avg_price = Column(Float, nullable=False)
    season = Column(String, nullable=False)

    crop = relationship("Crop", back_populates="prices")

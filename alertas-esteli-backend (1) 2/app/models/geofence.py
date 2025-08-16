from sqlalchemy import Column, String, Float
from app.db.session import Base

class Geofence(Base):
    __tablename__ = "geofences"
    id = Column(String(64), primary_key=True, index=True)
    lat = Column(Float, nullable=False)
    lng = Column(Float, nullable=False)
    radiusMeters = Column(Float, nullable=False)
    alertType = Column(String(50), nullable=False)

from sqlalchemy import Column, Integer, String, Float, BigInteger, Text
from app.db.session import Base

class Alert(Base):
    __tablename__ = "alerts"
    id = Column(BigInteger, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=False)
    severity = Column(String(20), nullable=False)  # critical | warning | info
    category = Column(String(50), nullable=False)  # sismo, inundacion, etc.
    startsAt = Column(BigInteger, nullable=False)  # epoch ms
    endsAt = Column(BigInteger, nullable=True)
    area = Column(String(120), nullable=True)
    lat = Column(Float, nullable=True)
    lon = Column(Float, nullable=True)

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.session import SessionLocal
from app.models.geofence import Geofence
from app.schemas.geofences import GeofenceIn, GeofenceOut

router = APIRouter(tags=["geofences"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/geofences", response_model=List[GeofenceOut])
def list_geofences(city: str = "esteli", db: Session = Depends(get_db)):
    return db.query(Geofence).all()

@router.post("/geofences", response_model=GeofenceOut)
def upsert_geofence(g: GeofenceIn, db: Session = Depends(get_db)):
    obj = db.get(Geofence, g.id)
    if obj is None:
        obj = Geofence(**g.model_dump())
        db.add(obj)
    else:
        for k, v in g.model_dump().items():
            setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from app.db.session import SessionLocal
from app.models.alert import Alert
from app.schemas.alerts import AlertIn, AlertOut

router = APIRouter(tags=["alerts"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/alerts", response_model=List[AlertOut])
def list_alerts(city: str = Query("Esteli"), db: Session = Depends(get_db)):
    # In future, filter by city/geometry; now return all latest first
    return db.query(Alert).order_by(Alert.startsAt.desc()).all()

@router.post("/alerts", response_model=AlertOut)
def upsert_alert(alert: AlertIn, db: Session = Depends(get_db)):
    obj = db.get(Alert, alert.id)
    if obj is None:
        obj = Alert(**alert.model_dump())
        db.add(obj)
    else:
        for k, v in alert.model_dump().items():
            setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

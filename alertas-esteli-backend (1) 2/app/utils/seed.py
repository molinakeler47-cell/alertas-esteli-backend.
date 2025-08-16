from app.db.session import SessionLocal
from app.models.geofence import Geofence

def seed_geofences():
    db = SessionLocal()
    if not db.query(Geofence).first():
        db.add_all([
            Geofence(id="rio_esteli", lat=13.0891, lng=-86.3547, radiusMeters=600, alertType="inundacion"),
            Geofence(id="ladera_norte", lat=13.1022, lng=-86.3562, radiusMeters=450, alertType="deslizamiento"),
        ])
        db.commit()
    db.close()

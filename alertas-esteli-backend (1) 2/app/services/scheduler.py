import os, time, math
from apscheduler.schedulers.background import BackgroundScheduler
from app.db.session import SessionLocal
from app.models.alert import Alert
import httpx
import time

scheduler = BackgroundScheduler()

CITY_LAT = float(os.getenv("CITY_CENTER_LAT", "13.091"))
CITY_LON = float(os.getenv("CITY_CENTER_LON", "-86.353"))
RADIUS_KM = float(os.getenv("ALERT_RADIUS_KM", "50"))

def _within_radius(lat, lon, r_km=RADIUS_KM):
    # Haversine
    from math import radians, sin, cos, sqrt, atan2
    R = 6371.0
    dlat = radians(lat - CITY_LAT)
    dlon = radians(lon - CITY_LON)
    a = sin(dlat/2)**2 + cos(radians(CITY_LAT))*cos(radians(lat))*sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a))
    return R * c <= r_km

def fetch_usgs_earthquakes():
    # Simple USGS feed (M2.5+ last day)
    url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/2.5_day.geojson"
    try:
        with httpx.Client(timeout=10) as client:
            r = client.get(url)
            r.raise_for_status()
            data = r.json()
        inserts = 0
        db = SessionLocal()
        for f in data.get("features", []):
            props = f.get("properties", {})
            coords = f.get("geometry", {}).get("coordinates", [None, None])
            lon, lat = coords[0], coords[1]
            if lat is None or lon is None:
                continue
            if not _within_radius(lat, lon):
                continue
            quake_id = int(props.get("time", int(time.time()*1000)))
            exists = db.get(Alert, quake_id)
            if exists: 
                continue
            alert = Alert(
                id=quake_id,
                title=f"Sismo M{props.get('mag')} cerca de Estelí",
                description=props.get("title", "Sismo reportado"),
                severity="warning",
                category="sismo",
                startsAt=int(props.get("time", int(time.time()*1000))),
                endsAt=None,
                area="Estelí",
                lat=float(lat),
                lon=float(lon),
            )
            db.add(alert)
            inserts += 1
        db.commit()
        db.close()
        if inserts:
            print(f"[scheduler] Inserted {inserts} earthquake alerts near Estelí")
    except Exception as e:
        print("[scheduler] USGS fetch error:", e)

def start_scheduler():
    try:
        scheduler.add_job(fetch_usgs_earthquakes, "interval", minutes=15, id="usgs")
        scheduler.start()
        print("[scheduler] started")
    except Exception as e:
        print("[scheduler] start error:", e)

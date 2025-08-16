from pydantic import BaseModel

class GeofenceIn(BaseModel):
    id: str
    lat: float
    lng: float
    radiusMeters: float
    alertType: str

class GeofenceOut(GeofenceIn):
    pass

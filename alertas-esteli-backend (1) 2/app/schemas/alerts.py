from pydantic import BaseModel
from typing import Optional

class AlertIn(BaseModel):
    id: int
    title: str
    description: str
    severity: str
    category: str
    startsAt: int
    endsAt: Optional[int] = None
    area: Optional[str] = None
    lat: Optional[float] = None
    lon: Optional[float] = None

class AlertOut(AlertIn):
    pass

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.fcm import send_to_topic

router = APIRouter(tags=["notify"])

class NotifyRequest(BaseModel):
    topic: str
    title: str
    body: str
    data: dict | None = None

@router.post("/notify")
async def notify(req: NotifyRequest):
    try:
        await send_to_topic(req.topic, req.title, req.body, req.data or {})
        return {"ok": True}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

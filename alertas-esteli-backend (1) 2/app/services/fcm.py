import os
import json
from typing import Dict, Any
import httpx
from google.auth.transport.requests import Request
from google.oauth2 import service_account
from google.auth import jwt

PROJECT_ID = os.getenv("FCM_PROJECT_ID", "")
SCOPES = ["https://www.googleapis.com/auth/firebase.messaging"]

def _get_access_token() -> str:
    creds = service_account.Credentials.from_service_account_file(
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"], scopes=SCOPES
    )
    request = Request()
    creds.refresh(request)
    return creds.token

async def send_to_topic(topic: str, title: str, body: str, data: Dict[str, Any]):
    token = _get_access_token()
    url = f"https://fcm.googleapis.com/v1/projects/{PROJECT_ID}/messages:send"
    message = {
        "message": {
            "topic": topic,
            "notification": {"title": title, "body": body},
            "data": {k: str(v) for k, v in data.items()},
        }
    }
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.post(url, headers=headers, json=message)
        r.raise_for_status()
        return r.json()

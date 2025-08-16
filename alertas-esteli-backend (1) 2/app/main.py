from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db.session import init_db
from app.routers import alerts, geofences, notify, health
from app.services.scheduler import start_scheduler

app = FastAPI(title="Alertas Estelí API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(alerts.router, prefix="/api")
app.include_router(geofences.router, prefix="/api")
app.include_router(notify.router, prefix="/api")

@app.on_event("startup")
async def on_startup():
    init_db()
    start_scheduler()


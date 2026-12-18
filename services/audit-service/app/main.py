from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from uuid import uuid4
from datetime import datetime, timezone
app = FastAPI(title="Audit Logging Service")
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^http://localhost(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
EVENTS = []
class Event(BaseModel):
    request_id: str
    action: str
    actor: str
    details: dict = {}
@app.get("/health")
def health(): return {"service":"audit-service","status":"ok"}
@app.post("/events")
def add_event(body: Event):
    item={"id":"EVT-"+uuid4().hex[:8].upper(),**body.model_dump(),"created_at":datetime.now(timezone.utc).isoformat()}
    EVENTS.append(item); return item
@app.get("/events")
def events(request_id: str | None = None):
    return [e for e in EVENTS if request_id is None or e["request_id"] == request_id]

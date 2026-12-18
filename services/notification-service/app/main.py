from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from uuid import uuid4
from datetime import datetime, timezone
app = FastAPI(title="Notification Service")
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^http://localhost(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
MESSAGES = []
class Notice(BaseModel):
    recipient: str
    message: str
@app.get("/health")
def health(): return {"service":"notification-service","status":"ok"}
@app.post("/notifications")
def send(body: Notice):
    item={"id":"NOT-"+uuid4().hex[:8].upper(),**body.model_dump(),"channel":"in-app-demo","created_at":datetime.now(timezone.utc).isoformat()}
    MESSAGES.append(item); return item
@app.get("/notifications")
def list_notifications(): return MESSAGES

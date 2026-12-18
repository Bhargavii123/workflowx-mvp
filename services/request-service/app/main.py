from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from uuid import uuid4
from datetime import datetime, timezone
app = FastAPI(title="Request Management Service")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8080",
        "http://localhost:9000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
REQUESTS = {}
class NewRequest(BaseModel):
    requester: str = "Asha Rao"
    employee_id: str = "E100"
    request_type: str = "purchase"
    title: str
    description: str = ""
    amount: float = Field(default=0, ge=0)
@app.get("/health")
def health(): return {"service":"request-service","status":"ok"}
@app.post("/requests")
def create_request(body: NewRequest):
    rid = "REQ-" + uuid4().hex[:8].upper()
    item = {"id":rid, **body.model_dump(), "status":"SUBMITTED", "created_at":datetime.now(timezone.utc).isoformat()}
    REQUESTS[rid] = item
    return item
@app.get("/requests")
def list_requests(): return list(REQUESTS.values())
@app.get("/requests/{request_id}")
def get_request(request_id: str):
    if request_id not in REQUESTS: raise HTTPException(404, "Request not found")
    return REQUESTS[request_id]
@app.patch("/requests/{request_id}/status")
def update_status(request_id: str, body: dict):
    if request_id not in REQUESTS: raise HTTPException(404, "Request not found")
    REQUESTS[request_id]["status"] = body.get("status", REQUESTS[request_id]["status"])
    return REQUESTS[request_id]

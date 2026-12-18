from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os, httpx
app = FastAPI(title="Approval Management Service")
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^http://localhost(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
ENGINE_URL = os.getenv("ENGINE_URL","http://workflow-engine:8005")
class Approval(BaseModel):
    request_id: str
    task_id: str
    approver: str
    decision: str
    comments: str = ""
@app.get("/health")
def health(): return {"service":"approval-service","status":"ok"}
@app.post("/approvals")
async def approve(body: Approval):
    if body.decision.lower() not in ("approved","rejected"):
        return {"error":"decision must be approved or rejected"}
    async with httpx.AsyncClient(timeout=10) as c:
        r = await c.post(f"{ENGINE_URL}/decision",json=body.model_dump())
        return r.json()

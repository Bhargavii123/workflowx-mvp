from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os, httpx
app = FastAPI(title="Reporting and Analytics Service")
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^http://localhost(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
REQUEST_URL=os.getenv("REQUEST_URL","http://request-service:8004")
TASK_URL=os.getenv("TASK_URL","http://task-service:8007")
async def fetch(url):
    async with httpx.AsyncClient(timeout=5) as c:
        r=await c.get(url); r.raise_for_status(); return r.json()
@app.get("/health")
def health(): return {"service":"reporting-service","status":"ok"}
@app.get("/summary")
async def summary():
    requests=await fetch(f"{REQUEST_URL}/requests")
    tasks=await fetch(f"{TASK_URL}/tasks")
    return {"total_requests":len(requests),
            "pending_requests":sum(1 for x in requests if x["status"]=="PENDING_APPROVAL"),
            "approved_requests":sum(1 for x in requests if x["status"]=="APPROVED"),
            "rejected_requests":sum(1 for x in requests if x["status"]=="REJECTED"),
            "pending_tasks":sum(1 for x in tasks if x["status"]=="PENDING")}

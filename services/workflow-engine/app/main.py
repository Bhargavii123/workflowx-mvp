from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os, httpx
app = FastAPI(title="Workflow Execution Engine")
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^http://localhost(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
REQUEST_URL = os.getenv("REQUEST_URL","http://request-service:8004")
RULES_URL = os.getenv("RULES_URL","http://rules-engine:8006")
TASK_URL = os.getenv("TASK_URL","http://task-service:8007")
AUDIT_URL = os.getenv("AUDIT_URL","http://audit-service:8011")
NOTIFY_URL = os.getenv("NOTIFY_URL","http://notification-service:8010")
PROCESSES = {}
async def post(url, payload):
    async with httpx.AsyncClient(timeout=5) as c:
        r = await c.post(url, json=payload); r.raise_for_status(); return r.json()
async def patch(url, payload):
    async with httpx.AsyncClient(timeout=5) as c:
        r = await c.patch(url, json=payload); r.raise_for_status(); return r.json()
async def get(url):
    async with httpx.AsyncClient(timeout=5) as c:
        r = await c.get(url); r.raise_for_status(); return r.json()
@app.get("/health")
def health(): return {"service":"workflow-engine","status":"ok"}
@app.post("/start/{request_id}")
async def start(request_id: str):
    req = await get(f"{REQUEST_URL}/requests/{request_id}")
    rules = await post(f"{RULES_URL}/evaluate", {"request_type":req["request_type"],"amount":req["amount"]})
    PROCESSES[request_id] = {"approvers":rules["approvers"],"step":0,"status":"IN_PROGRESS"}
    task = await post(f"{TASK_URL}/tasks", {"request_id":request_id,"approver":rules["approvers"][0],"stage":rules["approvers"][0]})
    await post(f"{AUDIT_URL}/events", {"request_id":request_id,"action":"WORKFLOW_STARTED","actor":"system","details":rules})
    await post(f"{NOTIFY_URL}/notifications", {"recipient":req["requester"],"message":f"Your request {request_id} is awaiting {rules['approvers'][0]} approval."})
    await patch(f"{REQUEST_URL}/requests/{request_id}/status", {"status":"PENDING_APPROVAL"})
    return {"workflow":"started","request_id":request_id,"first_task":task,"rules":rules}
class Decision(BaseModel):
    request_id: str
    task_id: str
    approver: str
    decision: str
    comments: str = ""
@app.post("/decision")
async def decision(body: Decision):
    process = PROCESSES.get(body.request_id)
    if not process: raise HTTPException(404,"Workflow process not found in this demo instance")
    await post(f"{TASK_URL}/tasks/{body.task_id}/complete", {})
    await post(f"{AUDIT_URL}/events", {"request_id":body.request_id,"action":"APPROVAL_"+body.decision.upper(),"actor":body.approver,"details":{"comments":body.comments}})
    if body.decision.lower() == "rejected":
        process["status"]="REJECTED"
        await post(f"{REQUEST_URL}/requests/{body.request_id}/status", {"status":"REJECTED"})
        await post(f"{NOTIFY_URL}/notifications", {"recipient":"Asha Rao","message":f"Request {body.request_id} was rejected."})
        return {"status":"REJECTED"}
    process["step"] += 1
    if process["step"] < len(process["approvers"]):
        next_approver = process["approvers"][process["step"]]
        task = await post(f"{TASK_URL}/tasks", {"request_id":body.request_id,"approver":next_approver,"stage":next_approver})
        await post(f"{NOTIFY_URL}/notifications", {"recipient":next_approver,"message":f"Request {body.request_id} needs your approval."})
        return {"status":"PENDING_APPROVAL","next_task":task}
    process["status"]="COMPLETED"
    await post(f"{REQUEST_URL}/requests/{body.request_id}/status", {"status":"APPROVED"})
    await post(f"{NOTIFY_URL}/notifications", {"recipient":"Asha Rao","message":f"Request {body.request_id} was fully approved."})
    return {"status":"APPROVED"}

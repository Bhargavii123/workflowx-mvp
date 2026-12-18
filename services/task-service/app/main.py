from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from uuid import uuid4
from datetime import datetime, timezone
app = FastAPI(title="Task Management Service")
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^http://localhost(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
TASKS = {}
class NewTask(BaseModel):
    request_id: str
    approver: str
    stage: str
@app.get("/health")
def health(): return {"service":"task-service","status":"ok"}
@app.post("/tasks")
def create_task(body: NewTask):
    tid = "TASK-" + uuid4().hex[:8].upper()
    task = {"id":tid, **body.model_dump(), "status":"PENDING", "created_at":datetime.now(timezone.utc).isoformat()}
    TASKS[tid] = task
    return task
@app.get("/tasks")
def list_tasks(status: str | None = None):
    vals = list(TASKS.values())
    return [t for t in vals if status is None or t["status"] == status]
@app.patch("/tasks/{task_id}/complete")
def complete_task(task_id: str):
    if task_id not in TASKS: raise HTTPException(404, "Task not found")
    TASKS[task_id]["status"] = "COMPLETED"
    return TASKS[task_id]

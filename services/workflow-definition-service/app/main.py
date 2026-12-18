from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI(title="Workflow Definition Service")
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^http://localhost(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
TEMPLATES = [
 {"id":"purchase-approval","name":"Purchase Approval","description":"Manager approval, followed by finance approval for requests above 10000","stages":["Manager","Finance"]},
 {"id":"software-access","name":"Software Access","description":"Manager approval for access requests","stages":["Manager"]}
]
@app.get("/health")
def health(): return {"service":"workflow-definition-service","status":"ok"}
@app.get("/templates")
def templates(): return TEMPLATES
@app.get("/templates/{template_id}")
def template(template_id: str):
    return next((t for t in TEMPLATES if t["id"] == template_id), {"error":"template not found"})

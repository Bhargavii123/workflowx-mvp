from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
app = FastAPI(title="Rules Engine")
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^http://localhost(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class Evaluation(BaseModel):
    request_type: str = "purchase"
    amount: float = 0
@app.get("/health")
def health(): return {"service":"rules-engine","status":"ok"}
@app.post("/evaluate")
def evaluate(body: Evaluation):
    if body.request_type == "software_access":
        approvers = ["Manager"]
    elif body.amount > 10000:
        approvers = ["Manager", "Finance"]
    else:
        approvers = ["Manager"]
    return {"approvers":approvers,"rule":"amount_threshold_v1","explanation":"Finance approval is required when purchase amount exceeds 10000." if "Finance" in approvers else "Manager approval is sufficient."}

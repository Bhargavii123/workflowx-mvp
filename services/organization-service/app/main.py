from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI(title="Organization Service")
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^http://localhost(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
EMPLOYEES = [
 {"id":"E100","name":"Asha Rao","department":"Engineering","manager":"Ravi Kumar","role":"employee"},
 {"id":"E101","name":"Ravi Kumar","department":"Engineering","manager":"Meera Shah","role":"manager"},
 {"id":"E102","name":"Meera Shah","department":"Finance","manager":"Director","role":"finance"}
]
@app.get("/health")
def health(): return {"service":"organization-service","status":"ok"}
@app.get("/employees")
def employees(): return EMPLOYEES
@app.get("/employees/{employee_id}")
def employee(employee_id: str):
    return next((e for e in EMPLOYEES if e["id"] == employee_id), {"error":"employee not found"})

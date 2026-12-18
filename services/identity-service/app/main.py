from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from uuid import uuid4

app = FastAPI(title="Identity Service")
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^http://localhost(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class Login(BaseModel):
    username: str
    password: str

@app.get("/health")
def health(): return {"service":"identity-service","status":"ok"}

@app.post("/login")
def login(body: Login):
    # Demo-only authentication. Replace with hashed passwords/OIDC before production.
    if not body.username.strip() or not body.password:
        return {"authenticated": False, "message": "Username and password required"}
    return {"authenticated": True, "access_token": str(uuid4()), "username": body.username, "role":"employee", "demo_only":True}

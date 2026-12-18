from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from uuid import uuid4
from datetime import datetime, timezone
app = FastAPI(title="Document Management Service")
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^http://localhost(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
DOCS = {}
class Document(BaseModel):
    request_id: str
    filename: str
    content_type: str = "application/octet-stream"
    uploaded_by: str
@app.get("/health")
def health(): return {"service":"document-service","status":"ok"}
@app.post("/documents")
def add_document(body: Document):
    did="DOC-"+uuid4().hex[:8].upper()
    DOCS[did]={"id":did,**body.model_dump(),"created_at":datetime.now(timezone.utc).isoformat()}
    return DOCS[did]
@app.get("/documents")
def documents(): return list(DOCS.values())

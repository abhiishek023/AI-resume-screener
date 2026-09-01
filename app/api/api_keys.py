"""
API Keys Router
Endpoints for developer API Key generation and ATS webhook security.
"""
from typing import List, Dict, Any
from fastapi import APIRouter
from pydantic import BaseModel

from app.data.store import store

router = APIRouter(prefix="/api-keys", tags=["Developer API Keys"])

class APIKeyCreateSchema(BaseModel):
    name: str = "Client ATS Integration Key"

@router.get("", response_model=List[Dict[str, Any]])
def list_api_keys():
    """List developer API keys generated for staffing integrations."""
    return store.get_api_keys()

@router.post("", response_model=Dict[str, Any], status_code=201)
def create_api_key(payload: APIKeyCreateSchema):
    """Generate a new API key for external ATS (Greenhouse, Lever, Workday) webhooks."""
    return store.create_api_key(payload.name)

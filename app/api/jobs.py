"""
Jobs API Router
Endpoints for managing job requisitions and screening requirements.
"""
from typing import List, Optional, Dict, Any
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from app.data.store import store

router = APIRouter(prefix="/jobs", tags=["Job Requisitions"])

class WeightSchema(BaseModel):
    skill: float = Field(0.40, ge=0.0, le=1.0)
    experience: float = Field(0.35, ge=0.0, le=1.0)
    education: float = Field(0.15, ge=0.0, le=1.0)
    semantic: float = Field(0.10, ge=0.0, le=1.0)

class JobCreateSchema(BaseModel):
    title: str
    department: str = "General"
    client_name: str = "Internal Client"
    location: str = "Remote"
    employment_type: str = "Full-Time"
    salary_range: str = "Competitive"
    description: str
    required_skills: List[str]
    preferred_skills: List[str] = []
    min_experience_years: int = 3
    required_education: str = "Bachelor's Degree"
    custom_criteria: List[str] = []
    weights: WeightSchema = WeightSchema()

@router.get("", response_model=List[Dict[str, Any]])
def list_jobs(status: Optional[str] = Query(None, description="Filter by status, e.g., 'Active'")):
    """List all active job requisitions."""
    return store.get_jobs(status=status)

@router.get("/{job_id}", response_model=Dict[str, Any])
def get_job_detail(job_id: str):
    """Retrieve details for a specific job requisition."""
    job = store.get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job requisition not found")
    return job

@router.post("", response_model=Dict[str, Any], status_code=201)
def create_job(payload: JobCreateSchema):
    """Create a new job requisition with custom skills and weights."""
    data = payload.model_dump()
    return store.create_job(data)

@router.put("/{job_id}", response_model=Dict[str, Any])
def update_job(job_id: str, payload: Dict[str, Any]):
    """Update job requisition parameters or weightings."""
    updated = store.update_job(job_id, payload)
    if not updated:
        raise HTTPException(status_code=404, detail="Job requisition not found")
    return updated

@router.delete("/{job_id}", response_model=Dict[str, Any])
def delete_job(job_id: str):
    """Delete a job requisition."""
    deleted = store.delete_job(job_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Job requisition not found")
    return {"status": "success", "message": f"Job {job_id} deleted successfully"}

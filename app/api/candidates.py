"""
Candidates API Router
Endpoints for candidate database operations, pipeline stage management, and side-by-side comparison.
"""
from typing import List, Optional, Dict, Any
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

from app.data.store import store
from app.services.ai_screener import AIScreener

router = APIRouter(prefix="/candidates", tags=["Candidates ATS Database"])

class StageUpdateSchema(BaseModel):
    stage: str # Applied, Screened, Shortlisted, Client Interview, Hired, Rejected

class CompareRequest(BaseModel):
    job_id: str
    candidate_ids: List[str]

@router.get("", response_model=List[Dict[str, Any]])
def list_candidates(stage: Optional[str] = Query(None, description="Filter by recruitment stage")):
    """List all candidate profiles in the ATS pool."""
    return store.get_candidates(stage=stage)

@router.get("/{candidate_id}", response_model=Dict[str, Any])
def get_candidate_detail(candidate_id: str):
    """Retrieve complete candidate profile detail."""
    candidate = store.get_candidate(candidate_id)
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate profile not found")
    return candidate

@router.put("/{candidate_id}/stage", response_model=Dict[str, Any])
def update_candidate_stage(candidate_id: str, payload: StageUpdateSchema):
    """Update candidate recruitment stage (e.g. Applied -> Shortlisted -> Client Interview)."""
    updated = store.update_candidate_stage(candidate_id, payload.stage)
    if not updated:
        raise HTTPException(status_code=404, detail="Candidate profile not found")
    return updated

@router.post("/compare", response_model=Dict[str, Any])
def compare_candidates(payload: CompareRequest):
    """Compare up to 3 candidates side-by-side against a specific job description."""
    job = store.get_job(payload.job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job requisition not found")
        
    candidates = [c for c in store.get_candidates() if c["id"] in payload.candidate_ids]
    if not candidates:
        raise HTTPException(status_code=400, detail="No matching candidate IDs provided")
        
    evaluations = []
    for cand in candidates:
        eval_res = AIScreener.evaluate_candidate(job, cand)
        evaluations.append(eval_res)
        
    evaluations.sort(key=lambda x: x["overall_match_score"], reverse=True)
    
    return {
        "job": job,
        "candidate_count": len(evaluations),
        "comparisons": evaluations
    }

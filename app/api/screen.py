"""
Screening API Router
Endpoints for triggering AI candidate matching, batch screening, and report exports.
"""
from typing import List, Optional, Dict, Any
from fastapi import APIRouter, HTTPException, Query, Response
from pydantic import BaseModel

from app.data.store import store
from app.services.ai_screener import AIScreener
from app.services.exporter import ShortlistExporter

router = APIRouter(prefix="/screen", tags=["AI Screening Engine"])

class SingleScreenRequest(BaseModel):
    job_id: str
    candidate_id: str
    custom_agency_directive: str = ""

class BatchScreenRequest(BaseModel):
    job_id: str
    candidate_ids: Optional[List[str]] = None # If None, screen all candidates
    custom_agency_directive: str = ""

class CustomAdhocScreenRequest(BaseModel):
    job_title: str = "Software Engineer"
    job_description: str
    required_skills: List[str]
    preferred_skills: List[str] = []
    min_experience_years: int = 3
    resume_text: str

@router.post("/single", response_model=Dict[str, Any])
def screen_single_candidate(payload: SingleScreenRequest):
    """Perform AI screening for a single candidate against a target job requisition."""
    job = store.get_job(payload.job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job requisition not found")
        
    candidate = store.get_candidate(payload.candidate_id)
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
        
    eval_result = AIScreener.evaluate_candidate(
        job=job,
        candidate=candidate,
        custom_prompt=payload.custom_agency_directive
    )
    
    # Save screening result
    store.save_screening_result(eval_result)
    return eval_result

@router.post("/batch", response_model=Dict[str, Any])
def batch_screen_candidates(payload: BatchScreenRequest):
    """Batch screen multiple candidates against a target job requisition and rank them by match score."""
    job = store.get_job(payload.job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job requisition not found")
        
    if payload.candidate_ids:
        candidates = [c for c in store.get_candidates() if c["id"] in payload.candidate_ids]
    else:
        candidates = store.get_candidates()
        
    results = []
    for cand in candidates:
        eval_res = AIScreener.evaluate_candidate(
            job=job,
            candidate=cand,
            custom_prompt=payload.custom_agency_directive
        )
        store.save_screening_result(eval_res)
        results.append(eval_res)
        
    # Sort descending by match score
    results.sort(key=lambda x: x["overall_match_score"], reverse=True)
    
    return {
        "job_id": job["id"],
        "job_title": job["title"],
        "total_screened": len(results),
        "rankings": results
    }

@router.post("/custom", response_model=Dict[str, Any])
def custom_adhoc_screening(payload: CustomAdhocScreenRequest):
    """Perform instant ad-hoc AI screening using raw job description and raw candidate resume text."""
    job_mock = {
        "id": "job-adhoc",
        "title": payload.job_title,
        "description": payload.job_description,
        "required_skills": payload.required_skills,
        "preferred_skills": payload.preferred_skills,
        "min_experience_years": payload.min_experience_years,
        "weights": {"skill": 0.40, "experience": 0.35, "education": 0.15, "semantic": 0.10}
    }
    
    from app.services.resume_parser import ResumeParser
    candidate_parsed = ResumeParser.parse_text(payload.resume_text, filename="Adhoc Resume")
    candidate_parsed["id"] = "cand-adhoc"
    
    eval_result = AIScreener.evaluate_candidate(job=job_mock, candidate=candidate_parsed)
    return eval_result

@router.get("/results/{job_id}", response_model=List[Dict[str, Any]])
def get_screening_results(job_id: str):
    """Retrieve saved historical screening results for a job requisition."""
    results = store.get_screenings_for_job(job_id)
    results.sort(key=lambda x: x.get("overall_match_score", 0), reverse=True)
    return results

@router.get("/export/{job_id}")
def export_shortlist(job_id: str, format: str = Query("csv", description="Format: csv, json, or html")):
    """Export shortlisted candidates in CSV, JSON, or Client HTML format."""
    job = store.get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job requisition not found")
        
    results = store.get_screenings_for_job(job_id)
    if not results:
        # Auto-trigger batch screen if no cached results exist
        candidates = store.get_candidates()
        results = [AIScreener.evaluate_candidate(job, c) for c in candidates]
        results.sort(key=lambda x: x["overall_match_score"], reverse=True)
        
    if format.lower() == "json":
        json_data = ShortlistExporter.to_json(results)
        return Response(content=json_data, media_type="application/json")
    elif format.lower() == "html":
        html_report = ShortlistExporter.to_client_html_report(job, results)
        return Response(content=html_report, media_type="text/html")
    else:
        csv_data = ShortlistExporter.to_csv(results)
        return Response(
            content=csv_data,
            media_type="text/csv",
            headers={"Content-Disposition": f"attachment; filename=shortlist_{job_id}.csv"}
        )

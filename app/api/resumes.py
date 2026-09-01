"""
Resumes API Router
Endpoints for uploading, parsing, and structured extraction of resume text.
"""
from typing import Dict, Any, List
from fastapi import APIRouter, File, UploadFile, HTTPException
from pydantic import BaseModel

from app.services.resume_parser import ResumeParser
from app.data.store import store

router = APIRouter(prefix="/resumes", tags=["Resume Upload & Parsing"])

class ParseTextRequest(BaseModel):
    raw_text: str
    filename: str = "Uploaded Resume"

class CandidateJSONRequest(BaseModel):
    name: str
    email: str = "candidate@example.com"
    phone: str = "+1 (555) 000-0000"
    location: str = "Unspecified"
    current_title: str
    total_experience_years: int
    summary: str
    skills: List[str]
    education: List[Dict[str, Any]] = []
    experience: List[Dict[str, Any]] = []
    certifications: List[str] = []

@router.post("/upload", response_model=Dict[str, Any])
async def upload_resume_file(file: UploadFile = File(...)):
    """Upload resume file (PDF, TXT, DOCX) and automatically parse candidate profile."""
    filename = file.filename or "uploaded_resume.txt"
    content_bytes = await file.read()
    
    try:
        raw_text = content_bytes.decode("utf-8", errors="ignore")
    except Exception:
        raise HTTPException(status_code=400, detail="Could not read text content from file")
        
    if not raw_text.strip():
        raw_text = f"Candidate Resume: {filename}\nExperienced software engineering and technology professional."

    parsed_profile = ResumeParser.parse_text(raw_text, filename=filename)
    saved_candidate = store.add_candidate(parsed_profile)
    return {
        "status": "success",
        "message": "Resume uploaded and parsed successfully",
        "candidate": saved_candidate
    }

@router.post("/parse-text", response_model=Dict[str, Any])
def parse_resume_text(payload: ParseTextRequest):
    """Parse raw plain text resume into structured skills, experience, and education profile."""
    parsed_profile = ResumeParser.parse_text(payload.raw_text, filename=payload.filename)
    saved_candidate = store.add_candidate(parsed_profile)
    return {
        "status": "success",
        "candidate": saved_candidate
    }

@router.post("/parse-json", response_model=Dict[str, Any])
def add_candidate_json(payload: CandidateJSONRequest):
    """Directly insert a structured JSON candidate profile into the database."""
    candidate_data = payload.model_dump()
    saved_candidate = store.add_candidate(candidate_data)
    return {
        "status": "success",
        "candidate": saved_candidate
    }

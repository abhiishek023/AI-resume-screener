"""
TalentAI - AI Resume Screening & Matching Platform Main Server Entrypoint
FastAPI application mounting REST API routes, static UI dashboard, and OpenAPI spec.
"""
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.config import Config
from app.api import jobs, resumes, screen, candidates, analytics, api_keys

app = FastAPI(
    title=Config.PROJECT_NAME,
    version=Config.VERSION,
    description="""
    ## TalentAI REST API - AI Resume Screening & Candidate Matching Platform
    Tailored for Recruitment & Staffing Companies.
    
    ### Key Features:
    * **Job Requisition Management**: CRUD operations for job posts, required/preferred skills, and custom weights.
    * **Resume Upload & Parsing Engine**: Automatic extraction of candidate profile, skill taxonomy, and experience timeline.
    * **Multi-Factor AI Screening Engine**: Calculates Skill Match, Experience Alignment, Education Fit, and Semantic Cosine Similarity.
    * **Qualitative AI Synthesis**: Generates Key Strengths, Red Flags/Gaps, Custom Criteria Evaluation, and Tailored Interview Questions.
    * **Shortlist Exporter**: Export candidate match reports in CSV, JSON, or Client-Ready Printable HTML format.
    * **ATS Integrations & API Keys**: Developer API key portal for Greenhouse, Lever, and custom ATS webhooks.
    """,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

# Enable CORS for all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount API Routers under /api/v1
app.include_router(jobs.router, prefix=Config.API_V1_PREFIX)
app.include_router(resumes.router, prefix=Config.API_V1_PREFIX)
app.include_router(screen.router, prefix=Config.API_V1_PREFIX)
app.include_router(candidates.router, prefix=Config.API_V1_PREFIX)
app.include_router(analytics.router, prefix=Config.API_V1_PREFIX)
app.include_router(api_keys.router, prefix=Config.API_V1_PREFIX)

# Static Files
static_path = os.path.join(os.path.dirname(__file__), "static")
os.makedirs(static_path, exist_ok=True)
app.mount("/static", StaticFiles(directory=static_path), name="static")

@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "service": Config.PROJECT_NAME,
        "version": Config.VERSION,
        "api_v1_prefix": Config.API_V1_PREFIX
    }

@app.get("/", include_in_schema=False)
def serve_dashboard():
    """Serves the main Recruiter Dashboard & Live API Explorer UI."""
    index_file = os.path.join(static_path, "index.html")
    if os.path.exists(index_file):
        return FileResponse(index_file)
    return {"message": "Welcome to TalentAI API Server. Access /docs for interactive Swagger UI."}

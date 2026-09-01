"""
TalentAI - AI Resume Screening Application Startup Runner
Run with: python run.py
"""
import uvicorn

if __name__ == "__main__":
    print("🚀 Starting TalentAI - AI Resume Screening & Matching Platform Server...")
    print("📍 Dashboard UI & Live API Explorer: http://localhost:8000")
    print("📑 Swagger OpenAPI Documentation: http://localhost:8000/docs")
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=False)

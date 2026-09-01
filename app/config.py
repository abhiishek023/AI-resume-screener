"""
Configuration settings for AI Resume Screening & Matching Platform API
"""
import os

class Config:
    PROJECT_NAME = "TalentAI - AI Resume Screening & Matching API"
    VERSION = "1.0.0"
    API_V1_PREFIX = "/api/v1"
    
    # Default Scoring Weights (Total = 1.0)
    DEFAULT_SKILL_WEIGHT = 0.40
    DEFAULT_EXPERIENCE_WEIGHT = 0.35
    DEFAULT_EDUCATION_WEIGHT = 0.15
    DEFAULT_SEMANTIC_WEIGHT = 0.10
    
    # Matching Thresholds
    EXCELLENT_MATCH_THRESHOLD = 85.0
    GOOD_MATCH_THRESHOLD = 70.0
    FAIR_MATCH_THRESHOLD = 50.0

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    STORAGE_DIR = os.path.join(BASE_DIR, "data", "storage")

os.makedirs(Config.STORAGE_DIR, exist_ok=True)

"""
Data Store service for AI Resume Screener Application
Handles JSON persistence for Jobs, Candidates, Screening Runs, and API Keys.
"""
import json
import hashlib
import re
import os
import uuid
from datetime import datetime
from typing import Dict, List, Optional, Any

from app.config import Config
from app.data.seed_data import INITIAL_JOBS, INITIAL_CANDIDATES

class DataStore:
    def __init__(self):
        self.jobs_file = os.path.join(Config.STORAGE_DIR, "jobs.json")
        self.candidates_file = os.path.join(Config.STORAGE_DIR, "candidates.json")
        self.screens_file = os.path.join(Config.STORAGE_DIR, "screenings.json")
        self.api_keys_file = os.path.join(Config.STORAGE_DIR, "api_keys.json")
        
        self._init_storage()

    def _init_storage(self):
        """Seed initial storage if files do not exist."""
        if not os.path.exists(self.jobs_file):
            self._save_json(self.jobs_file, INITIAL_JOBS)
        
        if not os.path.exists(self.candidates_file):
            self._save_json(self.candidates_file, INITIAL_CANDIDATES)
            
        if not os.path.exists(self.screens_file):
            self._save_json(self.screens_file, [])
            
        if not os.path.exists(self.api_keys_file):
            initial_keys = [
                {
                    "id": "key-001",
                    "name": "Primary Staffing Portal Key",
                    "key": "sk_live_talent_ai_994827a1b",
                    "created_at": "2026-08-01T00:00:00Z",
                    "last_used": "2026-09-01T15:00:00Z",
                    "requests_count": 342,
                    "status": "Active"
                },
                {
                    "id": "key-002",
                    "name": "Greenhouse ATS Webhook Sync",
                    "key": "sk_live_greenhouse_sync_48210c",
                    "created_at": "2026-08-10T12:00:00Z",
                    "last_used": "2026-09-01T14:20:00Z",
                    "requests_count": 128,
                    "status": "Active"
                }
            ]
            self._save_json(self.api_keys_file, initial_keys)

    def _read_json(self, file_path: str) -> List[Dict[str, Any]]:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []

    def _save_json(self, file_path: str, data: Any):
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    # --- Jobs ---
    def get_jobs(self, status: Optional[str] = None) -> List[Dict[str, Any]]:
        jobs = self._read_json(self.jobs_file)
        if status:
            return [j for j in jobs if j.get("status") == status]
        return jobs

    def get_job(self, job_id: str) -> Optional[Dict[str, Any]]:
        jobs = self.get_jobs()
        for j in jobs:
            if j["id"] == job_id:
                return j
        return None

    def create_job(self, job_data: Dict[str, Any]) -> Dict[str, Any]:
        jobs = self.get_jobs()
        if "id" not in job_data or not job_data["id"]:
            job_data["id"] = f"job-{uuid.uuid4().hex[:6]}"
        job_data["created_at"] = datetime.now().isoformat()
        if "status" not in job_data:
            job_data["status"] = "Active"
        jobs.insert(0, job_data)
        self._save_json(self.jobs_file, jobs)
        return job_data

    def update_job(self, job_id: str, updates: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        jobs = self.get_jobs()
        for j in jobs:
            if j["id"] == job_id:
                j.update(updates)
                self._save_json(self.jobs_file, jobs)
                return j
        return None

    def delete_job(self, job_id: str) -> bool:
        jobs = self.get_jobs()
        filtered = [j for j in jobs if j["id"] != job_id]
        if len(filtered) < len(jobs):
            self._save_json(self.jobs_file, filtered)
            return True
        return False

    # --- Candidates ---
    def get_candidates(self, stage: Optional[str] = None) -> List[Dict[str, Any]]:
        candidates = self._read_json(self.candidates_file)
        if stage:
            return [c for c in candidates if c.get("stage") == stage]
        return candidates

    def get_candidate(self, candidate_id: str) -> Optional[Dict[str, Any]]:
        candidates = self.get_candidates()
        for c in candidates:
            if c["id"] == candidate_id:
                return c
        return None

    def add_candidate(self, candidate_data: Dict[str, Any]) -> Dict[str, Any]:
        """Add candidate while preventing duplicate records."""
        candidates = self.get_candidates()

        email = str(candidate_data.get("email") or "").strip().lower()
        phone = re.sub(r"\D", "", str(candidate_data.get("phone") or ""))
        raw_text = str(candidate_data.get("raw_text") or "").strip().lower()
        fingerprint = hashlib.sha256(
            re.sub(r"\s+", " ", raw_text).encode("utf-8")
        ).hexdigest() if raw_text else ""

        for existing in candidates:
            old_email = str(existing.get("email") or "").strip().lower()
            old_phone = re.sub(r"\D", "", str(existing.get("phone") or ""))

            if email and email != "candidate@example.com" and old_email == email:
                return existing

            if len(phone) >= 8 and old_phone == phone:
                return existing

            if fingerprint and existing.get("resume_fingerprint") == fingerprint:
                return existing

        candidate_data.setdefault("id", f"cand-{uuid.uuid4().hex[:6]}")
        candidate_data.setdefault("created_at", datetime.now().isoformat())
        candidate_data.setdefault("stage", "Applied")

        if fingerprint:
            candidate_data["resume_fingerprint"] = fingerprint

        candidates.insert(0, candidate_data)
        self._save_json(self.candidates_file, candidates)
        return candidate_data

    def update_candidate_stage(self, candidate_id: str, stage: str) -> Optional[Dict[str, Any]]:
        candidates = self.get_candidates()
        for c in candidates:
            if c["id"] == candidate_id:
                c["stage"] = stage
                self._save_json(self.candidates_file, candidates)
                return c
        return None

    # --- Screenings ---
    def save_screening_result(self, screening_data: Dict[str, Any]) -> Dict[str, Any]:
        screens = self._read_json(self.screens_file)
        job_id = screening_data.get("job_id")
        candidate_id = screening_data.get("candidate_id")

        for i, existing in enumerate(screens):
            if (job_id and candidate_id
                and existing.get("job_id") == job_id
                and existing.get("candidate_id") == candidate_id):

                old_score = float(existing.get("overall_match_score") or 0)
                new_score = float(screening_data.get("overall_match_score") or 0)

                if new_score >= old_score:
                    screening_data["id"] = existing.get("id")
                    screening_data["timestamp"] = datetime.now().isoformat()
                    screens[i] = screening_data

                self._save_json(self.screens_file, screens)
                return screens[i]

        if "id" not in screening_data:
            screening_data["id"] = f"scr-{uuid.uuid4().hex[:6]}"
        screening_data["timestamp"] = datetime.now().isoformat()
        screens.insert(0, screening_data)
        self._save_json(self.screens_file, screens)
        return screening_data

    def get_screenings_for_job(self, job_id: str) -> List[Dict[str, Any]]:
        screens = self._read_json(self.screens_file)
        return [s for s in screens if s.get("job_id") == job_id]

    def get_screenings(self) -> List[Dict[str, Any]]:
        return self._read_json(self.screens_file)

    # --- API Keys ---
    def get_api_keys(self) -> List[Dict[str, Any]]:
        return self._read_json(self.api_keys_file)

    def create_api_key(self, name: str) -> Dict[str, Any]:
        keys = self.get_api_keys()
        new_key = {
            "id": f"key-{uuid.uuid4().hex[:6]}",
            "name": name,
            "key": f"sk_live_talent_ai_{uuid.uuid4().hex[:12]}",
            "created_at": datetime.now().isoformat(),
            "last_used": "Never",
            "requests_count": 0,
            "status": "Active"
        }
        keys.insert(0, new_key)
        self._save_json(self.api_keys_file, keys)
        return new_key

store = DataStore()

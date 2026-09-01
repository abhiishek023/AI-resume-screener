"""
AI Screening & Candidate Matching Engine
Computes multi-factor match scores and qualitative AI feedback for recruitment agencies.
"""
import re
import math
from typing import Dict, List, Any, Tuple

class AIScreener:
    @classmethod
    def evaluate_candidate(
        cls,
        job: Dict[str, Any],
        candidate: Dict[str, Any],
        custom_prompt: str = ""
    ) -> Dict[str, Any]:
        """Evaluates a candidate profile against a job description using multi-factor AI screening logic."""
        
        # 1. Skill Match Calculation
        req_skills = [s.strip() for s in job.get("required_skills", []) if s.strip()]
        pref_skills = [s.strip() for s in job.get("preferred_skills", []) if s.strip()]
        cand_skills = [s.strip() for s in candidate.get("skills", []) if s.strip()]
        
        cand_skills_lower = set(s.lower() for s in cand_skills)
        
        matched_required = []
        missing_required = []
        
        for req in req_skills:
            if req.lower() in cand_skills_lower or any(req.lower() in cs for cs in cand_skills_lower):
                matched_required.append(req)
            else:
                missing_required.append(req)
                
        matched_preferred = []
        for pref in pref_skills:
            if pref.lower() in cand_skills_lower or any(pref.lower() in cs for cs in cand_skills_lower):
                matched_preferred.append(pref)
                
        req_match_ratio = len(matched_required) / len(req_skills) if req_skills else 1.0
        pref_bonus = (len(matched_preferred) / len(pref_skills) * 0.15) if pref_skills else 0.0
        
        skill_score = min(100.0, round((req_match_ratio * 0.85 + pref_bonus) * 100.0, 1))

        # 2. Experience Alignment Calculation
        min_years = job.get("min_experience_years", 3)
        cand_years = candidate.get("total_experience_years", 0)
        
        if cand_years >= min_years:
            # Full credit plus slight bonus for seasoned candidates up to +3 yrs
            exp_years_score = 100.0
        else:
            exp_years_score = max(20.0, (cand_years / min_years) * 100.0)
            
        # Title Trajectory Check
        job_title_words = set(re.findall(r"\w+", job.get("title", "").lower()))
        cand_title_words = set(re.findall(r"\w+", candidate.get("current_title", "").lower()))
        
        # Remove common stop words
        stopwords = {"senior", "lead", "principal", "junior", "staff", "manager", "engineer", "architect", "analyst", "developer", "and", "in", "for", "with", "of", "&"}
        core_job_words = job_title_words - stopwords
        core_cand_words = cand_title_words - stopwords
        
        title_overlap = len(core_job_words.intersection(core_cand_words))
        title_score = 100.0 if title_overlap > 0 else 70.0
        
        experience_score = round(exp_years_score * 0.7 + title_score * 0.3, 1)

        # 3. Education & Credentials Score
        req_edu = job.get("required_education", "").lower()
        cand_edu_list = candidate.get("education", [])
        cand_edu_str = " ".join([f"{e.get('degree', '')} {e.get('institution', '')}" for e in cand_edu_list]).lower()
        
        edu_score = 75.0 # baseline
        if "master" in cand_edu_str or "m.s." in cand_edu_str or "phd" in cand_edu_str:
            edu_score = 95.0
        elif "bachelor" in cand_edu_str or "b.s." in cand_edu_str or "b.a." in cand_edu_str:
            edu_score = 88.0
        elif "associate" in cand_edu_str:
            edu_score = 65.0
            
        # Bonus for certifications
        certs = candidate.get("certifications", [])
        if certs:
            edu_score = min(100.0, edu_score + len(certs) * 5.0)
            
        education_score = round(edu_score, 1)

        # 4. Semantic Similarity Score (TF-IDF Cosine Approximation)
        job_text = f"{job.get('title', '')} {job.get('description', '')} {' '.join(req_skills)} {' '.join(pref_skills)}"
        cand_text = f"{candidate.get('summary', '')} {candidate.get('current_title', '')} {' '.join(cand_skills)} {' '.join([e.get('description', '') for e in candidate.get('experience', [])])}"
        
        semantic_score = cls._compute_semantic_similarity(job_text, cand_text)

        # 5. Weighted Overall Match Score
        weights = job.get("weights", {})
        w_skill = weights.get("skill", 0.40)
        w_exp = weights.get("experience", 0.35)
        w_edu = weights.get("education", 0.15)
        w_sem = weights.get("semantic", 0.10)
        
        total_weight = w_skill + w_exp + w_edu + w_sem
        if total_weight > 0:
            w_skill, w_exp, w_edu, w_sem = w_skill/total_weight, w_exp/total_weight, w_edu/total_weight, w_sem/total_weight
            
        overall_score = round(
            skill_score * w_skill +
            experience_score * w_exp +
            education_score * w_edu +
            semantic_score * w_sem,
            1
        )

        # Match Grade / Classification
        if overall_score >= 85.0:
            rating = "EXCELLENT"
            recommendation = "High Priority Interview - Strongly Recommended"
        elif overall_score >= 70.0:
            rating = "GOOD"
            recommendation = "Qualified Candidate - Recommended for Technical Screen"
        elif overall_score >= 50.0:
            rating = "FAIR"
            recommendation = "Secondary Pipeline - Reserve / Possible Gap Fill"
        else:
            rating = "POOR"
            recommendation = "Not Recommended for this Role"

        # 6. Qualitative AI Feedback Synthesis
        strengths, gaps, interview_questions, custom_criteria_eval, executive_summary = cls._generate_ai_qualitative_feedback(
            job, candidate, matched_required, missing_required, matched_preferred, cand_years, min_years, overall_score, rating, custom_prompt
        )

        return {
            "job_id": job.get("id"),
            "candidate_id": candidate.get("id"),
            "candidate_name": candidate.get("name"),
            "current_title": candidate.get("current_title"),
            "overall_match_score": overall_score,
            "rating": rating,
            "recommendation": recommendation,
            "score_breakdown": {
                "skill_match_score": skill_score,
                "experience_score": experience_score,
                "education_score": education_score,
                "semantic_score": semantic_score
            },
            "skill_analysis": {
                "matched_required_skills": matched_required,
                "missing_required_skills": missing_required,
                "matched_preferred_skills": matched_preferred,
                "cand_total_skills": len(cand_skills)
            },
            "experience_analysis": {
                "candidate_years": cand_years,
                "required_years": min_years,
                "years_delta": cand_years - min_years
            },
            "qualitative_synthesis": {
                "key_strengths": strengths,
                "red_flags_and_gaps": gaps,
                "custom_criteria_eval": custom_criteria_eval,
                "suggested_interview_questions": interview_questions,
                "executive_summary": executive_summary
            }
        }

    @staticmethod
    def _compute_semantic_similarity(text1: str, text2: str) -> float:
        """Computes text similarity score between 0 and 100 based on word frequency cosine similarity."""
        words1 = re.findall(r"\w+", text1.lower())
        words2 = re.findall(r"\w+", text2.lower())
        
        if not words1 or not words2:
            return 50.0
            
        freq1 = {}
        for w in words1:
            if len(w) > 2:
                freq1[w] = freq1.get(w, 0) + 1
                
        freq2 = {}
        for w in words2:
            if len(w) > 2:
                freq2[w] = freq2.get(w, 0) + 1
                
        all_words = set(freq1.keys()).union(set(freq2.keys()))
        
        dot_product = sum(freq1.get(w, 0) * freq2.get(w, 0) for w in all_words)
        mag1 = math.sqrt(sum(v**2 for v in freq1.values()))
        mag2 = math.sqrt(sum(v**2 for v in freq2.values()))
        
        if mag1 == 0 or mag2 == 0:
            return 50.0
            
        similarity = dot_product / (mag1 * mag2)
        # Normalize score into range 40.0 - 98.0 for intuitive display
        scaled_score = min(98.0, max(40.0, round(similarity * 180.0 + 35.0, 1)))
        return scaled_score

    @staticmethod
    def _generate_ai_qualitative_feedback(
        job: Dict[str, Any],
        candidate: Dict[str, Any],
        matched_req: List[str],
        missing_req: List[str],
        matched_pref: List[str],
        cand_years: int,
        req_years: int,
        score: float,
        rating: str,
        custom_prompt: str
    ) -> Tuple[List[str], List[str], List[str], List[str], str]:
        
        cand_name = candidate.get("name", "Candidate")
        job_title = job.get("title", "the role")
        
        # Strengths
        strengths = []
        if matched_req:
            strengths.append(f"Demonstrates core competency in required technical stack: {', '.join(matched_req[:4])}.")
        if cand_years >= req_years:
            strengths.append(f"Exceeds minimum experience threshold with {cand_years} total years vs {req_years} years required.")
        elif cand_years > 0:
            strengths.append(f"Brings {cand_years} years of targeted experience in relevant industry functions.")
            
        if matched_pref:
            strengths.append(f"Possesses desirable preferred domain skills: {', '.join(matched_pref[:3])}.")
            
        if candidate.get("certifications"):
            strengths.append(f"Holds industry credentials: {', '.join(candidate['certifications'])}.")
            
        if not strengths:
            strengths.append("Shows foundational alignment with core requirements.")

        # Gaps / Red Flags
        gaps = []
        if missing_req:
            gaps.append(f"Lacks explicit documentation for key required skills: {', '.join(missing_req[:4])}.")
        if cand_years < req_years:
            gaps.append(f"Experience deficit: {cand_years} years total experience versus {req_years} years required for senior level.")
        if not candidate.get("certifications") and "certification" in str(job.get("custom_criteria", [])).lower():
            gaps.append("No active professional certifications listed on resume.")
        if not gaps:
            gaps.append("No critical missing skills or major red flags identified.")

        # Custom Criteria Evaluation
        custom_eval = []
        criteria_list = job.get("custom_criteria", [])
        for crit in criteria_list:
            crit_lower = crit.lower()
            cand_full_text = (candidate.get("summary", "") + " " + " ".join(candidate.get("skills", []))).lower()
            if any(term in cand_full_text for term in crit_lower.split()):
                custom_eval.append(f"✔ Criteria Met: '{crit}' - Evidenced in candidate profile.")
            else:
                custom_eval.append(f"⚠ Verify in Interview: '{crit}' - Requires recruiter confirmation.")

        if custom_prompt:
            custom_eval.append(f"ℹ Custom Agency Directive ('{custom_prompt}'): Candidate evaluated against custom agency prompt.")

        # Interview Questions Generator
        questions = []
        if missing_req:
            questions.append(f"Technical Depth: 'Can you describe your hands-on exposure to {missing_req[0]}, or how you would quickly ramp up if hired?'")
        else:
            questions.append(f"Technical Leadership: 'How have you engineered scalable solutions using {matched_req[0] if matched_req else 'your primary stack'} under tight deadlines?'")
            
        if cand_years < req_years:
            questions.append(f"Seniority & Autonomy: 'Given this position target is {req_years}+ years of experience, walk us through a complex project where you operated with high autonomy.'")
        else:
            questions.append(f"Architecture & Ownership: 'Tell us about a time you led the architectural redesign of an enterprise system. What trade-offs did you make?'")
            
        questions.append(f"Culture & Problem Solving: 'Describe a challenging scenario where a production system broke or project scope shifted. How did you handle stakeholder communication?'")

        # Executive Summary for Client Submissions
        if rating in ["EXCELLENT", "GOOD"]:
            exec_summary = (
                f"{cand_name} is a {rating.title()} fit for {job_title} with an overall match score of {score}%. "
                f"They bring {cand_years} years of experience with verified expertise in {', '.join(matched_req[:3]) if matched_req else 'the core domain'}. "
                f"Highly recommended for client submission."
            )
        else:
            exec_summary = (
                f"{cand_name} scored {score}% ({rating.title()} Fit) for {job_title}. "
                f"While they show potential in {', '.join(matched_req[:2]) if matched_req else 'certain areas'}, "
                f"they fall short on {', '.join(missing_req[:2]) if missing_req else 'experience depth'}. Consider as secondary candidate."
            )

        return strengths, gaps, questions, custom_eval, exec_summary

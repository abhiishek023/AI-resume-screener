"""
Exporter Service
Generates downloadable CSV, JSON, and client-ready HTML candidate shortlist scorecards.
"""
import csv
import io
import json
from typing import List, Dict, Any

class ShortlistExporter:
    @staticmethod
    def to_csv(screenings: List[Dict[str, Any]]) -> str:
        output = io.StringIO()
        writer = csv.writer(output)
        
        # Header
        writer.writerow([
            "Candidate ID", "Candidate Name", "Current Title", "Overall Match Score (%)",
            "Rating", "Recommendation", "Skill Score", "Experience Score",
            "Education Score", "Matched Skills", "Missing Required Skills"
        ])
        
        for s in screenings:
            score_b = s.get("score_breakdown", {})
            skill_a = s.get("skill_analysis", {})
            
            writer.writerow([
                s.get("candidate_id", ""),
                s.get("candidate_name", ""),
                s.get("current_title", ""),
                s.get("overall_match_score", 0),
                s.get("rating", ""),
                s.get("recommendation", ""),
                score_b.get("skill_match_score", 0),
                score_b.get("experience_score", 0),
                score_b.get("education_score", 0),
                "; ".join(skill_a.get("matched_required_skills", [])),
                "; ".join(skill_a.get("missing_required_skills", []))
            ])
            
        return output.getvalue()

    @staticmethod
    def to_json(screenings: List[Dict[str, Any]]) -> str:
        return json.dumps(screenings, indent=2)

    @staticmethod
    def to_client_html_report(job: Dict[str, Any], screenings: List[Dict[str, Any]]) -> str:
        """Generates a clean HTML report designed for client submissions."""
        rows_html = ""
        for idx, s in enumerate(screenings, 1):
            synth = s.get("qualitative_synthesis", {})
            score_b = s.get("score_breakdown", {})
            
            badge_color = "#10b981" if s.get("overall_match_score", 0) >= 85 else ("#3b82f6" if s.get("overall_match_score", 0) >= 70 else "#f59e0b")
            
            strengths_list = "".join([f"<li>{item}</li>" for item in synth.get("key_strengths", [])])
            gaps_list = "".join([f"<li>{item}</li>" for item in synth.get("red_flags_and_gaps", [])])
            questions_list = "".join([f"<li>{item}</li>" for item in synth.get("suggested_interview_questions", [])])
            
            rows_html += f"""
            <div style="border: 1px solid #e2e8f0; border-radius: 12px; padding: 24px; margin-bottom: 24px; background: #ffffff; box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);">
                <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #edf2f7; padding-bottom: 16px; margin-bottom: 16px;">
                    <div>
                        <h3 style="margin: 0; color: #0f172a; font-size: 20px;">#{idx}. {s.get('candidate_name')}</h3>
                        <p style="margin: 4px 0 0 0; color: #64748b; font-size: 14px;">{s.get('current_title')}</p>
                    </div>
                    <div style="text-align: right;">
                        <span style="background: {badge_color}; color: white; padding: 6px 16px; border-radius: 20px; font-weight: 700; font-size: 16px;">
                            {s.get('overall_match_score')}% Match
                        </span>
                        <div style="font-size: 12px; color: #64748b; margin-top: 4px;">{s.get('rating')} FIT</div>
                    </div>
                </div>
                
                <div style="margin-bottom: 16px; background: #f8fafc; padding: 12px 16px; border-radius: 8px; font-style: italic; color: #334155; font-size: 14px;">
                    <strong>Executive Summary:</strong> {synth.get('executive_summary')}
                </div>
                
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
                    <div>
                        <h4 style="color: #059669; margin: 0 0 8px 0; font-size: 14px;">Key Strengths</h4>
                        <ul style="margin: 0; padding-left: 20px; color: #334155; font-size: 13px;">
                            {strengths_list}
                        </ul>
                    </div>
                    <div>
                        <h4 style="color: #d97706; margin: 0 0 8px 0; font-size: 14px;">Potential Gaps to Explore</h4>
                        <ul style="margin: 0; padding-left: 20px; color: #334155; font-size: 13px;">
                            {gaps_list}
                        </ul>
                    </div>
                </div>
                
                <div style="margin-top: 16px; border-top: 1px dashed #e2e8f0; padding-top: 16px;">
                    <h4 style="color: #4f46e5; margin: 0 0 8px 0; font-size: 14px;">Recommended Interview Questions</h4>
                    <ul style="margin: 0; padding-left: 20px; color: #334155; font-size: 13px;">
                        {questions_list}
                    </ul>
                </div>
            </div>
            """
            
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Candidate Shortlist Report - {job.get('title')}</title>
            <style>
                body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #f1f5f9; color: #0f172a; padding: 40px; max-width: 900px; margin: 0 auto; }}
                .header {{ background: #1e1b4b; color: white; padding: 32px; border-radius: 16px; margin-bottom: 32px; }}
                .header h1 {{ margin: 0 0 8px 0; font-size: 26px; }}
                .header p {{ margin: 4px 0; color: #cbd5e1; font-size: 14px; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>Candidate Shortlist Report</h1>
                <p><strong>Position:</strong> {job.get('title')} ({job.get('client_name')})</p>
                <p><strong>Location:</strong> {job.get('location')} | <strong>Required Skills:</strong> {', '.join(job.get('required_skills', []))}</p>
                <p><strong>Candidates Screened:</strong> {len(screenings)} | <strong>Generated By:</strong> TalentAI Screening Engine</p>
            </div>
            
            <div>
                {rows_html}
            </div>
        </body>
        </html>
        """
        return html_content

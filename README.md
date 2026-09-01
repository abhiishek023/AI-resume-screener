# 🎯 TalentAI - AI Resume Screening & Matching Platform API

An enterprise-grade, autonomous **AI Resume Screening & Candidate Matching Platform** built for recruitment and staffing agencies. Powered by a high-performance **FastAPI (Python 3.13)** backend, multi-factor AI scoring engine, and a modern glassmorphic recruiter web UI dashboard with interactive API documentation.

![Python](https://img.shields.io/badge/Python-3.13+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.141+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![OpenAPI](https://img.shields.io/badge/OpenAPI-Swagger-85EA2D?style=for-the-badge&logo=openapi-initiative&logoColor=black)
![License](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)

---

## 🌟 Key Features

### 1. ⚙️ Self-Contained RESTful API Engine
- **Job Requisitions API (`/api/v1/jobs`)**: Complete CRUD operations for job posts, required/preferred skills, custom candidate criteria, and custom scoring weightings.
- **Resume Upload & Parsing API (`/api/v1/resumes`)**: Automated parsing of PDF, DOCX, TXT, and JSON resumes extracting candidate skills, experience years, education, and certifications.
- **AI Match Engine API (`/api/v1/screen`)**: Multi-factor candidate match evaluation supporting single candidate, batch screening, and custom ad-hoc description parsing.
- **ATS Candidates API (`/api/v1/candidates`)**: Pipeline stage tracking (`Applied` ➔ `Screened` ➔ `Shortlisted` ➔ `Client Interview` ➔ `Hired`) and side-by-side candidate comparison.
- **Staffing Analytics API (`/api/v1/analytics`)**: Agency metrics dashboard tracking active requisitions, shortlist match scores, and time-to-hire velocity.
- **Developer API Key Portal (`/api/v1/api-keys`)**: Manage API keys for external ATS integrations (Greenhouse, Lever, Workday).

### 2. 🧠 Multi-Factor AI Screening Engine
- **Skill Alignment Score (0-100%)**: Evaluates exact and semantic skill overlap against job requirements + preferred skills bonus.
- **Experience Alignment Score (0-100%)**: Evaluates career longevity, title progression, and seniority fit.
- **Education & Credentials Score (0-100%)**: Degree level evaluation and industry credentials verification (AWS, CKA, Tableau, etc.).
- **Semantic Similarity Score (0-100%)**: Cosine TF-IDF similarity between job descriptions and resume text.
- **Qualitative AI Synthesis**: Automatically generates:
  - 🌟 **Verified Key Strengths**
  - ⚠️ **Potential Gaps & Red Flags**
  - 🎯 **Tailored Recruiter Interview Questions**
  - 📋 **Executive Client Summary** (ready for candidate submission packages)

### 3. 🖥️ Recruiter Dashboard UI & Live API Explorer
- **Visual Requisition Hub**: Active job openings with job details and quick actions.
- **Drag & Drop Upload Studio**: Drop multi-format resumes with real-time parsing previews.
- **Ranked Candidate Shortlist**: Interactive candidate ranker sorted by match score with color-coded badges (*Excellent*, *Good*, *Fair*, *Poor*).
- **Side-by-Side Compare**: Multi-candidate side-by-side comparison modal.
- **Shortlist Exporters**: Download candidate match scorecards in CSV, JSON, or Client-Ready Printable HTML format.
- **Live API Studio**: Test API endpoints with interactive JSON payloads, cURL generator, and code snippets (Python, cURL).

---

## 🚀 Quick Start Guide

### Prerequisites
- **Python 3.10+** (Python 3.13 recommended)
- **Git**

### Installation

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/ai-resume-screener.git
   cd ai-resume-screener
   ```

2. **Set up Virtual Environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application**:
   ```bash
   python run.py
   ```

5. **Open in Browser**:
   - 🎯 **Recruiter Dashboard**: [http://localhost:8000](http://localhost:8000)
   - 📑 **Swagger OpenAPI Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 📡 API Endpoint Overview

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/v1/jobs` | List all job requisitions |
| `POST` | `/api/v1/jobs` | Create a new job requisition |
| `DELETE`| `/api/v1/jobs/{job_id}` | Delete a job requisition |
| `POST` | `/api/v1/resumes/upload` | Upload & parse resume file (PDF/DOCX/TXT) |
| `POST` | `/api/v1/screen/single` | AI screening for a single candidate |
| `POST` | `/api/v1/screen/batch` | Batch screen all candidates against a job |
| `GET` | `/api/v1/screen/export/{job_id}` | Export shortlist report (`csv`, `json`, `html`) |
| `POST` | `/api/v1/candidates/compare` | Side-by-side comparison for up to 3 candidates |
| `GET` | `/api/v1/analytics/dashboard` | Retrieve staffing agency metrics |

---

## 🛠 Tech Stack

- **Backend**: FastAPI, Uvicorn, Pydantic, Jinja2, PyYAML
- **Frontend**: HTML5, CSS3 (Vanilla Glassmorphic Theme), Modern ES6 JavaScript
- **API Standard**: OpenAPI v3 (Swagger UI / ReDoc)
- **Data Storage**: JSON Datastore with pre-seeded datasets

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

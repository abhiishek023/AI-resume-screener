"""
Pre-seeded recruitment data for staffing and recruitment companies
Contains realistic jobs and candidate resumes across engineering, AI/ML, cloud, and analytics.
"""

INITIAL_JOBS = [
    {
        "id": "job-101",
        "title": "Senior Full Stack Engineer (Python & React)",
        "department": "Engineering",
        "client_name": "FinTech Velocity Inc.",
        "location": "Remote / New York, NY",
        "employment_type": "Full-Time",
        "salary_range": "$140,000 - $175,000",
        "description": "We are seeking a Senior Full Stack Engineer to lead design and development of our microservices architecture and client dashboard. Responsibilities include building scalable RESTful APIs in Python (FastAPI/Django), crafting responsive React/TypeScript interfaces, optimizing PostgreSQL databases, and deploying on AWS containerized infrastructure (Docker, Kubernetes).",
        "required_skills": ["Python", "React", "TypeScript", "FastAPI", "PostgreSQL", "REST API", "Docker"],
        "preferred_skills": ["Kubernetes", "AWS", "Redis", "GraphQL", "CI/CD", "Tailwind CSS"],
        "min_experience_years": 5,
        "required_education": "Bachelor's in Computer Science or equivalent experience",
        "custom_criteria": ["Startup or high-growth environment experience", "Experience with high-throughput API design"],
        "weights": {
            "skill": 0.40,
            "experience": 0.35,
            "education": 0.15,
            "semantic": 0.10
        },
        "status": "Active",
        "created_at": "2026-08-15T09:00:00Z"
    },
    {
        "id": "job-102",
        "title": "Lead AI / ML Product Manager",
        "department": "Product",
        "client_name": "Apex AI Labs",
        "location": "Hybrid / San Francisco, CA",
        "employment_type": "Full-Time",
        "salary_range": "$160,000 - $200,000",
        "description": "Apex AI Labs is looking for a Lead AI/ML Product Manager to drive product roadmap for LLM-powered enterprise automation agents. You will work closely with research scientists, data engineers, and enterprise customers to define model performance benchmarks, evaluation pipelines, fine-tuning features, and API integrations.",
        "required_skills": ["Product Management", "Machine Learning", "LLMs", "Agile/Scrum", "API Design", "Data Analytics"],
        "preferred_skills": ["Python", "LangChain", "Prompt Engineering", "SQL", "User Research", "A/B Testing"],
        "min_experience_years": 6,
        "required_education": "Bachelor's or Master's in STEM or Business",
        "custom_criteria": ["Proven track record launching enterprise AI products", "Strong technical background in NLP/Generative AI"],
        "weights": {
            "skill": 0.35,
            "experience": 0.40,
            "education": 0.15,
            "semantic": 0.10
        },
        "status": "Active",
        "created_at": "2026-08-18T10:30:00Z"
    },
    {
        "id": "job-103",
        "title": "Principal Cloud Infrastructure Architect",
        "department": "Cloud & Infrastructure",
        "client_name": "Global HealthCloud Solutions",
        "location": "Remote / Austin, TX",
        "employment_type": "Contract (12 Months)",
        "salary_range": "$95 - $120 / hr",
        "description": "Seeking a Principal Cloud Architect to design HIPAA-compliant multi-region AWS and Azure cloud architectures. Responsibilities include implementing Infrastructure as Code (Terraform), establishing zero-trust security postures, managing Kubernetes clusters (EKS/AKS), and optimizing cloud spend across enterprise workloads.",
        "required_skills": ["AWS", "Terraform", "Kubernetes", "Cloud Security", "CI/CD", "Linux", "Python"],
        "preferred_skills": ["Azure", "HIPAA Compliance", "Ansible", "Datadog", "Serverless", "BGP / Networking"],
        "min_experience_years": 8,
        "required_education": "Bachelor's in Computer Engineering, CS, or IT",
        "custom_criteria": ["AWS Certified Solutions Architect Professional", "Healthcare or regulated industry experience"],
        "weights": {
            "skill": 0.45,
            "experience": 0.35,
            "education": 0.10,
            "semantic": 0.10
        },
        "status": "Active",
        "created_at": "2026-08-20T14:15:00Z"
    },
    {
        "id": "job-104",
        "title": "Senior Healthcare Data Analyst",
        "department": "Analytics",
        "client_name": "OmniMed Analytics",
        "location": "Boston, MA",
        "employment_type": "Full-Time",
        "salary_range": "$110,000 - $135,000",
        "description": "OmniMed Analytics is seeking a Data Analyst with extensive experience in SQL, Python, Tableau, and health data pipelines (EHR, claims). You will build executive dashboards, perform cohort analysis, analyze clinical trial metrics, and present actionable insights to medical directors and operations leads.",
        "required_skills": ["SQL", "Python", "Tableau", "Data Visualization", "ETL", "Healthcare Data"],
        "preferred_skills": ["R", "Snowflake", "dbt", "PowerBI", "Statistical Analysis", "ICD-10 / Claims"],
        "min_experience_years": 4,
        "required_education": "Bachelor's in Health Informatics, Data Science, Statistics, or CS",
        "custom_criteria": ["Experience with large-scale clinical claims or EHR datasets"],
        "weights": {
            "skill": 0.40,
            "experience": 0.30,
            "education": 0.20,
            "semantic": 0.10
        },
        "status": "Active",
        "created_at": "2026-08-22T11:00:00Z"
    }
]

INITIAL_CANDIDATES = [
    {
        "id": "cand-001",
        "name": "Sarah Jenkins",
        "email": "sarah.jenkins@example.com",
        "phone": "+1 (555) 234-5678",
        "location": "New York, NY",
        "current_title": "Senior Full Stack Engineer",
        "total_experience_years": 7,
        "summary": "Full stack software engineer with 7 years of hands-on experience designing REST APIs in Python/FastAPI, frontend architecture in React/TypeScript, and DevOps pipelines with AWS & Docker. Passionate about clean code, unit testing, and scalable microservices.",
        "skills": ["Python", "FastAPI", "React", "TypeScript", "PostgreSQL", "Docker", "AWS", "Redis", "REST API", "Git", "Jest", "CI/CD"],
        "education": [
            {
                "degree": "B.S. in Computer Science",
                "institution": "Columbia University",
                "year": 2019
            }
        ],
        "experience": [
            {
                "title": "Senior Full Stack Engineer",
                "company": "PayFlow Financial",
                "duration": "2022 - Present (4 yrs)",
                "description": "Architected microservices using Python FastAPI and React with TypeScript, servicing 2M+ monthly active users. Reduced API p99 latency by 35% through Redis caching and query optimization. Managed Docker container builds and AWS ECS deployments."
            },
            {
                "title": "Software Engineer",
                "company": "CloudMatrix Inc.",
                "duration": "2019 - 2022 (3 yrs)",
                "description": "Built interactive React frontends and Django backend APIs. Implemented PostgreSQL database schemas and automated CI/CD pipelines via GitHub Actions."
            }
        ],
        "certifications": ["AWS Certified Developer Associate"],
        "stage": "Screened",
        "created_at": "2026-08-25T10:00:00Z"
    },
    {
        "id": "cand-002",
        "name": "Marcus Vance",
        "email": "marcus.vance@example.com",
        "phone": "+1 (555) 876-5432",
        "location": "San Francisco, CA",
        "current_title": "Senior AI Product Manager",
        "total_experience_years": 8,
        "summary": "Technical Product Leader with 8 years building enterprise AI & SaaS platforms. Deep specialization in Generative AI, LLM evaluation pipelines, fine-tuning workflows, and developer APIs. Successfully shipped 3 zero-to-one AI products generating $12M+ ARR.",
        "skills": ["Product Management", "Machine Learning", "LLMs", "Prompt Engineering", "Agile/Scrum", "API Design", "Data Analytics", "Python", "SQL", "User Research", "A/B Testing"],
        "education": [
            {
                "degree": "M.S. in Computer Science (Artificial Intelligence)",
                "institution": "Stanford University",
                "year": 2018
            },
            {
                "degree": "B.S. in Business Administration",
                "institution": "UC Berkeley",
                "year": 2016
            }
        ],
        "experience": [
            {
                "title": "Lead AI Product Manager",
                "company": "Cognitive AI Inc.",
                "duration": "2022 - Present (4 yrs)",
                "description": "Led cross-functional team of 14 ML engineers and product designers building automated enterprise AI agents. Defined benchmark metrics, RAG architecture criteria, and enterprise security guardrails."
            },
            {
                "title": "Product Manager - ML Infrastructure",
                "company": "DataPulse Tech",
                "duration": "2018 - 2022 (4 yrs)",
                "description": "Spearheaded feature store and model monitoring product development used by 200+ data science teams."
            }
        ],
        "certifications": ["Certified Scrum Product Owner (CSPO)"],
        "stage": "Shortlisted",
        "created_at": "2026-08-26T11:30:00Z"
    },
    {
        "id": "cand-003",
        "name": "David Thorne",
        "email": "david.thorne@example.com",
        "phone": "+1 (555) 345-6789",
        "location": "Austin, TX",
        "current_title": "Principal Cloud Architect",
        "total_experience_years": 11,
        "summary": "Enterprise Cloud Architect specializing in AWS/Azure infrastructure automation, Terraform IaC, Kubernetes (EKS/AKS), and HIPAA/SOC2 security compliance. Experienced in managing multi-million dollar annual cloud budgets and migrating legacy monolithic apps to cloud-native microservices.",
        "skills": ["AWS", "Azure", "Terraform", "Kubernetes", "Cloud Security", "CI/CD", "Linux", "Python", "HIPAA Compliance", "Ansible", "Datadog", "Docker"],
        "education": [
            {
                "degree": "B.S. in Computer Engineering",
                "institution": "University of Texas at Austin",
                "year": 2015
            }
        ],
        "experience": [
            {
                "title": "Principal Cloud Architect",
                "company": "BioCloud Health Solutions",
                "duration": "2021 - Present (5 yrs)",
                "description": "Designed HIPAA-compliant AWS EKS platform with Terraform modular IaC across 4 regions. Reduced cloud compute costs by 28% while improving system availability to 99.99% uptime."
            },
            {
                "title": "Senior DevOps & Infrastructure Engineer",
                "company": "Enterprise Tech Partners",
                "duration": "2015 - 2021 (6 yrs)",
                "description": "Automated deployment pipelines for 50+ microservices using AWS, Ansible, Kubernetes, and Datadog monitoring."
            }
        ],
        "certifications": [
            "AWS Certified Solutions Architect Professional",
            "Certified Kubernetes Administrator (CKA)"
        ],
        "stage": "Client Interview",
        "created_at": "2026-08-27T09:15:00Z"
    },
    {
        "id": "cand-004",
        "name": "Elena Rostova",
        "email": "elena.rostova@example.com",
        "phone": "+1 (555) 456-7890",
        "location": "Boston, MA",
        "current_title": "Lead Healthcare Data Analyst",
        "total_experience_years": 6,
        "summary": "Data Analyst with 6 years in healthcare, clinical trial analytics, and claims data processing. Proficient in SQL, Python, Tableau, Snowflake, and ETL pipeline creation. Adept at turning complex healthcare data into actionable insights for executive leadership.",
        "skills": ["SQL", "Python", "Tableau", "Snowflake", "ETL", "Healthcare Data", "Data Visualization", "R", "dbt", "Statistical Analysis", "ICD-10 / Claims"],
        "education": [
            {
                "degree": "M.S. in Health Informatics",
                "institution": "Boston University",
                "year": 2020
            },
            {
                "degree": "B.S. in Statistics",
                "institution": "Northeastern University",
                "year": 2018
            }
        ],
        "experience": [
            {
                "title": "Senior Healthcare Data Analyst",
                "company": "Mass General Health Analytics",
                "duration": "2022 - Present (4 yrs)",
                "description": "Developed interactive Tableau executive dashboards analyzing EHR data for over 450,000 patients. Built scalable Snowflake & dbt data pipelines in Python and SQL."
            },
            {
                "title": "Data Analyst",
                "company": "BioPharm Solutions",
                "duration": "2020 - 2022 (2 yrs)",
                "description": "Analyzed clinical trial outcomes using SQL and R. Produced statistical variance reports for FDA compliance submissions."
            }
        ],
        "certifications": ["Tableau Desktop Certified Professional"],
        "stage": "Screened",
        "created_at": "2026-08-28T14:20:00Z"
    },
    {
        "id": "cand-005",
        "name": "Alex Chen",
        "email": "alex.chen@example.com",
        "phone": "+1 (555) 567-8901",
        "location": "Seattle, WA",
        "current_title": "Full Stack Developer",
        "total_experience_years": 4,
        "summary": "Full Stack Developer with experience building modern web applications using Python (Flask/Django), JavaScript/React, PostgreSQL, and Docker. Eager learner with background in agile team environments.",
        "skills": ["Python", "Flask", "React", "JavaScript", "PostgreSQL", "REST API", "Docker", "Git", "HTML/CSS"],
        "education": [
            {
                "degree": "B.S. in Information Technology",
                "institution": "University of Washington",
                "year": 2022
            }
        ],
        "experience": [
            {
                "title": "Full Stack Developer",
                "company": "Nexus Web Systems",
                "duration": "2022 - Present (4 yrs)",
                "description": "Developed web applications with Flask backends and React frontends. Integrated third-party payment APIs and optimized PostgreSQL database queries."
            }
        ],
        "certifications": [],
        "stage": "Applied",
        "created_at": "2026-08-29T10:00:00Z"
    },
    {
        "id": "cand-006",
        "name": "Priya Sharma",
        "email": "priya.sharma@example.com",
        "phone": "+1 (555) 678-9012",
        "location": "Chicago, IL",
        "current_title": "DevOps Engineer",
        "total_experience_years": 5,
        "summary": "DevOps engineer with solid background in AWS cloud services, Terraform provisioning, Docker container management, and CI/CD pipelines. Transitioning towards Cloud Solutions Architect roles.",
        "skills": ["AWS", "Terraform", "Docker", "CI/CD", "Linux", "Python", "Bash", "Monitoring", "Git"],
        "education": [
            {
                "degree": "B.S. in Computer Science",
                "institution": "Illinois Institute of Technology",
                "year": 2021
            }
        ],
        "experience": [
            {
                "title": "DevOps Engineer",
                "company": "Midwest Data Cloud",
                "duration": "2021 - Present (5 yrs)",
                "description": "Configured AWS EC2, S3, RDS, and ECS clusters using Terraform scripts. Built automated Jenkins and GitHub Actions pipelines for developer deployments."
            }
        ],
        "certifications": ["AWS Certified Solutions Architect Associate"],
        "stage": "Applied",
        "created_at": "2026-08-30T16:45:00Z"
    },
    {
        "id": "cand-007",
        "name": "Jordan Miller",
        "email": "jordan.miller@example.com",
        "phone": "+1 (555) 789-0123",
        "location": "Denver, CO",
        "current_title": "Product Marketing Manager",
        "total_experience_years": 5,
        "summary": "Marketing professional specializing in tech products, content strategy, customer acquisition, and brand campaigns. Basic understanding of data analytics and user personas.",
        "skills": ["Product Marketing", "Content Strategy", "SEO", "Google Analytics", "Brand Management", "Market Research", "Social Media"],
        "education": [
            {
                "degree": "B.A. in Communications & Marketing",
                "institution": "University of Colorado Boulder",
                "year": 2021
            }
        ],
        "experience": [
            {
                "title": "Product Marketing Manager",
                "company": "Summit Digital Agency",
                "duration": "2021 - Present (5 yrs)",
                "description": "Managed GTM product campaigns for SaaS products. Increased organic website lead conversions by 40%."
            }
        ],
        "certifications": ["HubSpot Content Marketing Certified"],
        "stage": "Applied",
        "created_at": "2026-08-31T09:30:00Z"
    },
    {
        "id": "cand-008",
        "name": "Michael Chang",
        "email": "michael.chang@example.com",
        "phone": "+1 (555) 890-1234",
        "location": "San Jose, CA",
        "current_title": "Lead Software Architect & AI Developer",
        "total_experience_years": 9,
        "summary": "Polyglot engineer and architect with 9 years of experience in Python, TypeScript, React, GraphQL, Docker, FastAPI, and ML model integration. Proven leadership managing distributed team of 8 engineers.",
        "skills": ["Python", "React", "TypeScript", "FastAPI", "PostgreSQL", "Docker", "Kubernetes", "GraphQL", "AWS", "Machine Learning", "REST API", "CI/CD"],
        "education": [
            {
                "degree": "M.S. in Computer Engineering",
                "institution": "San Jose State University",
                "year": 2017
            }
        ],
        "experience": [
            {
                "title": "Lead Architect",
                "company": "Silicon Edge Technologies",
                "duration": "2020 - Present (6 yrs)",
                "description": "Designed enterprise microservices using FastAPI, GraphQL, and React/TypeScript. Managed multi-cloud AWS/GCP Kubernetes deployments."
            }
        ],
        "certifications": ["AWS Certified Solutions Architect"],
        "stage": "Shortlisted",
        "created_at": "2026-08-31T11:00:00Z"
    }
]

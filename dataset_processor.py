# dataset_processor.py

import pandas as pd
import re
from collections import defaultdict

# ── Skill Keywords List ───────────────────────────────────────
SKILL_KEYWORDS = [
    "python", "java", "javascript", "typescript", "c++", "c#", "r", "swift",
    "kotlin", "dart", "php", "ruby", "scala", "go", "rust", "matlab",
    "html", "css", "react", "nodejs", "angular", "vue", "bootstrap", "tailwind",
    "webpack", "redux", "express", "django", "flask", "fastapi", "spring",
    "machine learning", "deep learning", "neural networks", "nlp", "computer vision",
    "tensorflow", "pytorch", "scikit-learn", "keras", "opencv", "transformers",
    "pandas", "numpy", "matplotlib", "seaborn", "plotly", "tableau", "power bi",
    "sql", "mysql", "postgresql", "mongodb", "redis", "oracle", "sqlite",
    "nosql", "firebase", "dynamodb", "cassandra", "elasticsearch",
    "aws", "azure", "google cloud", "docker", "kubernetes", "terraform",
    "jenkins", "ansible", "ci/cd", "devops", "mlops", "linux", "bash scripting",
    "git", "github", "agile", "scrum", "jira", "rest api", "graphql",
    "microservices", "networking", "security", "cryptography", "ethical hacking",
    "penetration testing", "wireshark", "nmap", "firewalls",
    "data analysis", "data visualization", "data wrangling", "feature engineering",
    "statistics", "probability", "data structures", "algorithms",
    "object oriented programming", "debugging", "testing", "figma", "adobe xd",
    "unity", "unreal engine", "blender", "flutter", "react native", "android", "ios",
    "wordpress", "shopify", "seo", "cloud computing", "serverless", "lambda",
    "load balancing", "vpc", "iam", "prometheus", "grafana", "nginx",
    "model deployment", "data pipelines", "etl", "hadoop", "spark", "airflow",
    "jupyter", "excel", "power bi", "uml", "requirements gathering",
    "stakeholder management", "business intelligence", "reporting",
]


def preprocess_text(text):
    """Clean text."""
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s\+\#]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def extract_skills_from_description(description):
    """Extract skills from a job description."""
    text = preprocess_text(description)
    found = []
    for skill in SKILL_KEYWORDS:
        pattern = r'\b' + re.escape(skill.lower()) + r'\b'
        if re.search(pattern, text):
            found.append(skill)
    return found


def load_and_process_dataset(csv_path="job_title_des.csv"):
    """Load CSV and extract skills per job role dynamically."""
    try:
        df = pd.read_csv(csv_path)
        df.columns = [c.strip() for c in df.columns]

        # Find correct column names
        title_col = [c for c in df.columns if 'title' in c.lower()][0]
        desc_col  = [c for c in df.columns if 'desc' in c.lower()][0]

        role_skills = defaultdict(list)

        for _, row in df.iterrows():
            title = str(row[title_col]).strip()
            desc  = str(row[desc_col]).strip()
            skills = extract_skills_from_description(desc)
            role_skills[title].extend(skills)

        # Get top unique skills per role
        final_skills = {}
        for role, skills in role_skills.items():
            skill_counts = {}
            for s in skills:
                skill_counts[s] = skill_counts.get(s, 0) + 1
            # Sort by frequency and get top 20
            top_skills = sorted(skill_counts, key=skill_counts.get, reverse=True)[:20]
            if top_skills:
                final_skills[role] = top_skills

        return final_skills

    except Exception as e:
        print(f"Error loading dataset: {e}")
        return {}


def get_dynamic_career_skills(csv_path="job_title_des.csv"):
    """Get career skills from dataset + fallback to manual if needed."""
    from skill_database import CAREER_SKILLS as MANUAL_SKILLS

    dynamic_skills = load_and_process_dataset(csv_path)

    # Merge dynamic with manual skills
    merged = dict(MANUAL_SKILLS)
    for role, skills in dynamic_skills.items():
        if role not in merged:
            merged[role] = skills
        else:
            # Combine and deduplicate
            combined = list(dict.fromkeys(merged[role] + skills))
            merged[role] = combined[:25]

    return merged
import json
import requests
import json
import re
from app.services.ai_client import call_ai

def extract_with_ai(text: str, api_key: str):

    prompt = f"""
Extract structured data from this CV.

Return ONLY valid JSON with:
- nom
- prenom
- email
- telephone
- pays
- skills (array)
- resume
- experience
- education
- languages
- seniority
- domain

CV TEXT:
{text}
"""

    return call_ai(
        prompt=prompt,
        system="You are a CV data extraction assistant.",
        api_key=api_key
    )

def extract_job_with_ai(text: str, api_key: str):
    prompt = f"""
    Extract job data.

    Return ONLY valid JSON.

    Fields:
    - title
    - skills (IMPORTANT: always extract at least 3 if possible)
    - seniority
    - domain

    If missing, infer from context.

    Job:
    {text}
    """

    job = call_ai(prompt, "You extract job data.", api_key)

    # 🔥 fallback intelligent
    if not job.get("skills"):
        job["skills"] = []

    return job

def match(candidate, job):

    c_skills = set(normalize_list(candidate.get("skills", [])))
    j_skills = set(normalize_list(job.get("skills", [])))

    if not j_skills:
        return 0

    matched = c_skills.intersection(j_skills)

    skill_score = min((len(matched) / len(j_skills)) * 50, 50)
    seniority_score = seniority_get_score(candidate.get("seniority"), job.get("seniority")) * 1.2  # boost
    domain_score = 10
    return round(skill_score + seniority_score + domain_score, 2)

def normalize(text_list):
    if not isinstance(text_list, list):
        return []

    result = []

    for t in text_list:
        if isinstance(t, str):
            result.append(t.lower().strip())

        elif isinstance(t, dict):
            # gérer format IA languages
            if "langue" in t:
                result.append(t["langue"].lower().strip())
            elif "language" in t:
                result.append(t["language"].lower().strip())

    return result

def normalize_skill(s: str):
    s = s.lower().strip()

    if "php" in s:
        return "php"

    if "mysql" in s or "sql" in s:
        return "mysql"

    if "html" in s:
        return "html"

    if "css" in s:
        return "css"

    if "rest" in s and "api" in s:
        return "rest api"

    if "git" in s:
        return "git"

    return s

def normalize_list(lst):
    return [normalize_skill(x) for x in lst if isinstance(x, str)]

def normalize_domain(d):
    d = d.lower()

    if "web" in d:
        return "software development"

    return d

def normalize_seniority(s):
    if not s:
        return ""

    s = s.lower()

    patterns = {
        "senior": ["senior", "sr", "lead", "expert"],
        "mid": ["mid", "mid-level", "mid level", "intermediate"],
        "junior": ["junior", "jr", "entry", "beginner"]
    }

    for level, keys in patterns.items():
        if any(k in s for k in keys):
            return level

    return ""

def seniority_get_score(candidate, job):

    c = normalize_seniority(candidate)
    j = normalize_seniority(job)
    if not c or not j:
        return 5

    if c == j:
        return 20

    if c == "senior" and j == "mid":
        return 20   # full compatible

    if c == "senior" and j == "junior":
        return 18

    if c == "mid" and j == "senior":
        return 10   # under-qualified

    if c == "mid" and j == "junior":
        return 18

    if c == "junior" and j == "mid":
        return 10

    if c == "junior" and j == "senior":
        return 0    # hard mismatch

    return 5

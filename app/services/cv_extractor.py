import re


SKILLS_DB = [
    "python",
    "java",
    "php",
    "docker",
    "kubernetes",
    "sql",
    "mysql",
    "postgresql",
    "fastapi",
    "django",
    "flask",
    "symfony",
    "laravel",
    "javascript",
    "typescript",
    "react",
    "vue",
    "git",
    "linux",
    "pandas"
]

COUNTRIES = [
    "mauritius", "france", "canada", "india",
    "madagascar", "usa", "uk"
]

def extract_name(text: str):

    lines = text.split("\n")

    for line in lines:
        line = line.strip()

        if len(line.split()) >= 2 and line.replace(" ", "").isalpha():
            parts = line.split()
            return parts[0], parts[1]

    return None, None

def extract_email(text: str):
    match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)

    return match.group(0) if match else None

def extract_phone(text: str):
    match = re.search(r'(\+?\d[\d\s\-]{7,15})', text)

    return match.group(0) if match else None

def extract_skills(text: str):

    found_skills = []

    text_lower = text.lower()

    for skill in SKILLS_DB:
        if skill in text_lower:
            found_skills.append(skill)

    return list(set(found_skills))

def extract_country(text: str):

    text_lower = text.lower()

    for country in COUNTRIES:
        if country in text_lower:
            return country

    return None

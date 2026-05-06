def match_candidate_to_job(candidate: dict, job: dict):

    score = 0
    max_score = 100

    # skills matching (poids 50)
    candidate_skills = set([s.lower() for s in candidate.get("skills", [])])
    job_skills = set([s.lower() for s in job.get("skills", [])])

    if job_skills:
        matched = candidate_skills.intersection(job_skills)
        skill_score = (len(matched) / len(job_skills)) * 50
        score += skill_score

    # seniority matching (poids 20)
    if candidate.get("seniority") == job.get("seniority"):
        score += 20

    # domain matching (poids 10)
    if candidate.get("domain") == job.get("domain"):
        score += 10

    # bonus languages (poids 10)
    if "English" in candidate.get("languages", []):
        score += 10

    return round(score, 2)
from fastapi import APIRouter, UploadFile, File, Form
from app.services.file_service import save_uploaded_file
from app.services.pdf_parser import extract_text_from_pdf
from app.services.ai_extractor import extract_with_ai as extract_cv
from app.services.ai_extractor import extract_job_with_ai
from app.services.ai_extractor import match
from app.services.matcher import match_candidate_to_job
from app.services.cv_extractor import (
    extract_email,
    extract_phone,
    extract_name,
    extract_country,
    extract_skills
)
import os

router = APIRouter()


@router.post("/upload-cv/")
async def upload_cv(file: UploadFile = File(...)):

    file_path = save_uploaded_file(file)

    text = extract_text_from_pdf(file_path)

    nom, prenom = extract_name(text)

    data = {
        "nom": nom,
        "prenom": prenom,
        "email": extract_email(text),
        "telephone": extract_phone(text),
        "pays": extract_country(text),
        "skills": extract_skills(text)
    }

    excel_file = export_to_excel(data)

    return {
        "data": data,
        "excel": excel_file
    }
@router.post("/upload-cv-ai/")
async def upload_cv_ai(file: UploadFile = File(...)):

    file_path = save_uploaded_file(file)

    text = extract_text_from_pdf(file_path)

    api_key = os.getenv("OPENAI_API_KEY")

    data = extract_with_ai(text, api_key)

    excel_file = export_to_excel(data)

    return {
        "data": data,
        "excel": excel_file
    }

@router.post("/match-cv-job/")
async def match_cv_job(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):
    # save file
    file_path = save_uploaded_file(file)

    # extract CV text
    text = extract_text_from_pdf(file_path)

    api_key = os.getenv("OPENAI_API_KEY")

    # CV AI
    candidate = extract_cv(text, api_key)

    if "error" in candidate:
        return {"error": "cv_failed", "details": candidate}

    # JOB AI
    job = extract_job_with_ai(job_description, api_key)

    if "error" in job:
        return {"error": "job_failed", "details": job}

    # MATCH SCORE
    score = match(candidate, job)

    return {
        "candidate": candidate,
        "job": job,
        "matching_score": score
    }

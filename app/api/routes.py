from fastapi import APIRouter, UploadFile, File
from app.services.file_service import save_uploaded_file
from app.services.pdf_parser import extract_text_from_pdf
from app.services.cv_extractor import (
    extract_email,
    extract_phone,
    extract_name,
    extract_country,
    extract_skills
)
from app.services.excel_exporter import export_to_excel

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
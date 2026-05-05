from fastapi import APIRouter, UploadFile, File
from app.services.file_service import save_uploaded_file

router = APIRouter()


@router.get("/")
def root():
    return {"message": "API is running 🚀"}


@router.post("/upload-cv/")
async def upload_cv(file: UploadFile = File(...)):

    file_path = save_uploaded_file(file)

    return {
        "filename": file.filename,
        "stored_at": file_path
    }
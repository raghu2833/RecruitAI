from fastapi import FastAPI, UploadFile, File
import os
import shutil

from app.pdf_reader import extract_text

app = FastAPI(
    title="RecruitAI API",
    version="1.0.0"
)

UPLOAD_FOLDER = "resumes"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "RecruitAI API is Running"
    }


@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    resume_text = extract_text(file_path)

    return {
        "filename": file.filename,
        "resume_text": resume_text
    }
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os

from backend.pdf_service import extract_text_from_pdf

app = FastAPI()

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Intelligent Document Processing Platform"
    }


@app.get("/health")
def health():
    return {
        "status": "Healthy",
        "message": "API is running successfully"
    }


@app.post("/upload")
def upload_file(file: UploadFile = File(...)):
    os.makedirs("uploads", exist_ok=True)
    os.makedirs("extracted_text", exist_ok=True)

    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text_from_pdf(file_path)

    with open("extracted_text/output.txt", "w", encoding="utf-8") as f:
        f.write(text)

    print(text)

    return {
        "filename": file.filename,
        "message": "File uploaded and processed successfully",
        "word_count": len(text.split()),
        "character_count": len(text),
        "extracted_text": text
    }
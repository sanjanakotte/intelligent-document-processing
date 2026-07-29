from fastapi import FastAPI, UploadFile, File
import shutil
from backend.pdf_service import extract_text_from_pdf

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to Intelligent Document Processing Platform!"
    }

@app.get("/health")
def health():
    return {
        "status": "Healthy",
        "message": "API is running successfully"
    }
@app.post("/upload")
def upload_file(file: UploadFile = File(...)):
    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
         shutil.copyfileobj(file.file, buffer)

    text = extract_text_from_pdf(file_path)

    with open("extracted_text/output.txt", "w", encoding="utf-8") as f:
         f.write(text)

    print(text)

    return {
        
             "filename": file.filename,
             "message": "File uploaded and processed successfully!",
             "word_count": len(text.split()),
             "character_count": len(text),
             "extracted_text": text
}
    
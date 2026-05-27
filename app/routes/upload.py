from fastapi import APIRouter, UploadFile, File
import shutil
import os

from app.services.extract_text import extract_text
from app.services.chunker import chunk_legal_document

router = APIRouter()

UPLOAD_FOLDER = "uploads"


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    # Create file path
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    # Saving  file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extracting text from document
    extracted_text = extract_text(file_path)

    # Chunk document into legal clauses
    clauses = chunk_legal_document(extracted_text)

    #response
    return {
        "filename": file.filename,
        "total_clauses": len(clauses),
        "clauses": clauses[:5]
    }
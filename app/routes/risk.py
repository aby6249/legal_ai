from fastapi import APIRouter, UploadFile, File
import shutil
import os

from app.services.extract_text import extract_text
from app.services.chunker import chunk_legal_document
from app.services.risk_scorer import score_clause_risk
from app.services.supabase_client import supabase

router = APIRouter()

UPLOAD_FOLDER = "uploads"


@router.post("/risk-analysis")
async def risk_analysis(
    file: UploadFile = File(...)
):

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    extracted_text = extract_text(file_path)

    clauses = chunk_legal_document(extracted_text)

    risk_results = []

    for clause in clauses:

        result = score_clause_risk(clause)

        risk_results.append(result)

        supabase.table("risks").insert({
            "filename": file.filename,
            "clause_title": result["title"],
            "risk_level": result["risk_level"],
            "risk_score": result["risk_score"],
            "ai_explanation": result["ai_explanation"]
        }).execute()

    return {
        "filename": file.filename,
        "total_clauses": len(clauses),
        "risk_analysis": risk_results
    }
from fastapi import APIRouter, UploadFile, File
import shutil
import os

from app.services.extract_text import extract_text
from app.services.chunker import chunk_legal_document
from app.services.comparator import compare_clauses
from app.services.risk_delta import calculate_risk_delta
from app.services.supabase_client import supabase

router = APIRouter()

UPLOAD_FOLDER = "uploads"


@router.post("/compare")
async def compare_documents(
    old_file: UploadFile = File(...),
    new_file: UploadFile = File(...)
):

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    # saving old
    old_path = os.path.join(
        UPLOAD_FOLDER,
        old_file.filename
    )

    with open(old_path, "wb") as buffer:
        shutil.copyfileobj(old_file.file, buffer)

    # SAVing new
    new_path = os.path.join(
        UPLOAD_FOLDER,
        new_file.filename
    )

    with open(new_path, "wb") as buffer:
        shutil.copyfileobj(new_file.file, buffer)

    # Extracting text
    old_text = extract_text(old_path)
    new_text = extract_text(new_path)

    # Chunk docs
    old_clauses = chunk_legal_document(old_text)
    new_clauses = chunk_legal_document(new_text)

    # Comoparing
    comparison = compare_clauses(
        old_clauses,
        new_clauses
    )

    # Add risk
    for item in comparison:

        item["risk_delta"] = calculate_risk_delta(
            item["status"],
            item.get("old_content", ""),
            item.get("new_content", "")
        )

    # Save to supa base
    supabase.table("comparisons").insert({
        "old_filename": old_file.filename,
        "new_filename": new_file.filename,
        "total_changes": len(comparison)
    }).execute()

    return {
        "old_filename": old_file.filename,
        "new_filename": new_file.filename,
        "total_changes": len(comparison),
        "results": comparison
    }
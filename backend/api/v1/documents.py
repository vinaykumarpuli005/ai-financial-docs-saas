"""Document processing routes for v1 API."""

import time
import uuid
from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile

router = APIRouter(prefix="/v1/documents", tags=["documents"])

# In-memory "database" for demo purposes
documents_db: dict = {}


@router.post(
    "/upload",
    response_model="DocumentUploadResponse",
    summary="Upload and process financial document",
)
async def upload_document(file: UploadFile = File(...)):
    """
    Upload a financial document for AI-powered processing.

    Supports:
    - PDF invoices, receipts, bank statements
    - PNG/JPG scanned documents
    - Text extraction + entity recognition

    Returns document ID and initial extraction results.
    """
    # Validate file type
    allowed_types = [
        "application/pdf",
        "image/png",
        "image/jpeg",
        "image/jpg",
    ]
    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type: {file.content_type}. "
            "Use PDF, PNG, or JPEG.",
        )

    # Generate unique document ID
    document_id = str(uuid.uuid4())

    # Save uploaded file
    upload_dir = Path("uploads")
    upload_dir.mkdir(exist_ok=True)

    file_path = upload_dir / f"{document_id}_{file.filename}"
    with file_path.open("wb") as buffer:
        import shutil

        shutil.copyfileobj(file.file, buffer)

    # Simulate processing time
    processing_time = 1.5  # TODO: Replace with actual ML processing

    # Placeholder extraction results
    extracted_data = {
        "vendor": "Unknown",
        "total_amount": 0.0,
        "date": "",
        "line_items": [],
    }

    # Store in "database"
    documents_db[document_id] = {
        "document_id": document_id,
        "filename": file.filename,
        "status": "processed",
        "extracted_data": extracted_data,
        "processing_time": processing_time,
        "word_count": 0,
        "uploaded_at": time.time(),
    }

    return {
        "document_id": document_id,
        "filename": file.filename,
        "status": "processed",
        "extracted_data": extracted_data,
        "processing_time": processing_time,
        "word_count": 0,
    }


@router.get(
    "/{document_id}",
    summary="Get document processing status",
)
async def get_document(document_id: str):
    """Retrieve processing status and extracted data for a document."""
    if document_id not in documents_db:
        raise HTTPException(status_code=404, detail="Document not found")

    doc = documents_db[document_id]
    return {
        "document_id": doc["document_id"],
        "filename": doc["filename"],
        "status": doc["status"],
        "extracted_data": doc["extracted_data"],
        "processing_time": doc["processing_time"],
        "word_count": doc["word_count"],
    }

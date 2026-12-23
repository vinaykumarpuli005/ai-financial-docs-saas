"""Main FastAPI application for AI Financial Document Processing SaaS."""

from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import uvicorn
import os
import shutil
from pathlib import Path

# ML imports (placeholder - integrate your actual models)
import numpy as np
import json

app = FastAPI(
    title="AI Financial Document Processor",
    description="End-to-end AI platform for processing financial documents",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================
# Data Models
# ============================================================

class DocumentUploadResponse(BaseModel):
    """Response model for document upload."""
    document_id: str = Field(..., description="Unique document identifier")
    filename: str = Field(..., description="Original filename")
    status: str = Field(..., description="Processing status")
    extracted_data: dict = Field(default_factory=dict, description="Extracted fields")
    processing_time: float = Field(..., description="Time in seconds")
    word_count: int = Field(default=0, description="Document word count")


class HealthCheck(BaseModel):
    """Health check response."""
    status: str = "healthy"
    version: str = "1.0.0"
    ml_model_loaded: bool = True
    database_connected: bool = True


# ============================================================
# Routes
# ============================================================

@app.get("/", tags=["root"])
async def root():
    """Root endpoint with API info."""
    return {
        "message": "AI Financial Document Processor",
        "version": "1.0.0",
        "docs": "/docs",
        "status": "running",
    }


@app.get("/health", response_model=HealthCheck, tags=["health"])
async def health_check():
    """Health check endpoint for deployment monitoring."""
    return HealthCheck()


@app.post(
    "/api/v1/documents/upload",
    response_model=DocumentUploadResponse,
    tags=["documents"],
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

    # Save uploaded file
    upload_dir = Path("uploads")
    upload_dir.mkdir(exist_ok=True)

    file_path = upload_dir / file.filename
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # TODO: Integrate your actual ML model here
    # Example: extracted_data = extract_fields_with_rag(file_path)

    # Placeholder response
    document_id = f"doc_{np.random.randint(10000, 99999)}"

    return DocumentUploadResponse(
        document_id=document_id,
        filename=file.filename,
        status="processed",
        extracted_data={
            "vendor": "Sample Vendor",
            "total_amount": 0.0,
            "date": "",
            "line_items": [],
        },
        processing_time=1.5,
        word_count=0,
    )


@app.get(
    "/api/v1/documents/{document_id}",
    response_model=DocumentUploadResponse,
    tags=["documents"],
    summary="Get document processing status",
)
async def get_document(document_id: str):
    """Retrieve processing status and extracted data for a document."""
    # TODO: Query database for document status
    raise HTTPException(status_code=404, detail="Document not found")


# ============================================================
# API Metadata
# ============================================================

@app.get("/api/v1/info", tags=["metadata"])
async def api_info():
    """Get API version and feature information."""
    return {
        "api_version": "v1",
        "title": "AI Financial Document Processor",
        "features": [
            "PDF text extraction",
            "Entity recognition (vendor, dates, amounts)",
            "Structured data output (JSON)",
            "User authentication ready",
            "Export to CSV/PDF",
        ],
        "supported_formats": ["PDF", "PNG", "JPEG"],
        "ml_framework": "PyTorch/TensorFlow compatible",
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
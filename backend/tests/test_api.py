"""Tests for the FastAPI backend."""

import os
import sys

import pytest
from fastapi.testclient import TestClient

# Add backend directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app import app

client = TestClient(app)


def test_root_endpoint():
    """Test root endpoint returns 200."""
    response = client.get("/")
    assert response.status_code == 200
    assert "AI Financial Document Processor" in response.json()["message"]


def test_health_check():
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert response.json()["ml_model_loaded"] is True


def test_api_info():
    """Test API info endpoint."""
    response = client.get("/api/v1/info")
    assert response.status_code == 200
    assert "api_version" in response.json()
    assert "features" in response.json()


def test_upload_wrong_file_type():
    """Test uploading an unsupported file type."""
    files = {"file": ("test.txt", b"hello world", "text/plain")}
    response = client.post("/api/v1/documents/upload", files=files)
    assert response.status_code == 400
    assert "Unsupported file type" in response.json()["detail"]


def test_upload_pdf():
    """Test uploading a valid PDF file."""
    files = {"file": ("test.pdf", b"%PDF-1.4", "application/pdf")}
    response = client.post("/api/v1/documents/upload", files=files)
    assert response.status_code == 200
    assert "document_id" in response.json()
    assert response.json()["status"] == "processed"

# AI Financial Document Processor

[![CI Pipeline](https://github.com/vinaykumarpuli005/ai-financial-docs-saas/actions/workflows/ci.yml/badge.svg)](https://github.com/vinaykumarpuli005/ai-financial-docs-saas/actions/workflows/ci.yml)
[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109-009688.svg)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/docker-ready-2496ED.svg)](https://www.docker.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A production-ready full-stack AI platform for extracting structured data from financial documents (invoices, receipts, bank statements).

Built by **Vinay Kumar Puli** — ML Engineer & Data Scientist specializing in banking and finance AI systems.
 
📊 **GitHub:** https://github.com/vinaykumarpuli005/ai-financial-docs-saas  
🌐 **Portfolio:** https://vinaykumarpuli005.github.io/portfolio/

![App Screenshot](docs/screenshot.png)

---

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [Getting Started](#getting-started)
- [Docker Deployment](#docker-deployment)
- [API Documentation](#api-documentation)
- [ML Integration](#ml-integration)
- [Testing](#testing)
- [CI/CD](#ci-cd)
- [Contributing](#contributing)
- [License](#license)

---

## Features

| Feature | Description |
|---------|-------------|
| 📄 **PDF/Image Upload** | Upload invoices, receipts, and bank statements |
| 🤖 **AI-Powered Extraction** | Extract vendor, amount, date, line items using ML |
| 🔍 **Entity Recognition** | Named entity recognition for financial entities |
| 📊 **Structured Output** | JSON-formatted extracted data |
| 🏗️ **Full-Stack Architecture** | FastAPI backend + modern frontend |
| 🐳 **Docker Ready** | One-command deployment with docker-compose |
| 🔄 **CI/CD Pipeline** | GitHub Actions with testing and linting |
| 🔐 **Auth Ready** | SQLAlchemy user models included |
| 📈 **Coverage** | Pytest with coverage reporting |

---

## Tech Stack

### Backend
- **Framework:** FastAPI (Python)
- **Database:** SQLAlchemy + SQLite/PostgreSQL
- **ML:** PyTorch / TensorFlow compatible
- **Validation:** Pydantic v2
- **Testing:** Pytest

### Frontend
- **Language:** HTML5 + CSS (Tailwind CSS) + JavaScript
- **Styling:** Tailwind CSS (via CDN)
- **HTTP:** Fetch API

### DevOps
- **Containerization:** Docker + docker-compose
- **CI/CD:** GitHub Actions
- **Deployment:** Render / Railway / AWS EC2 / Heroku

---

## Architecture

```
ai-financial-docs-saas/
├── backend/                    # FastAPI application
│   ├── app.py                  # Main FastAPI app entry point
│   ├── api/v1/documents.py     # Document upload routes
│   ├── db/models.py            # SQLAlchemy models
│   ├── db/database.py          # DB session management
│   ├── models/model_template.py # ML model integration template
│   ├── requirements.txt        # Python dependencies
│   └── tests/test_api.py       # Backend tests
├── frontend/                   # Frontend application
│   └── index.html              # Upload UI with Tailwind CSS
├── Dockerfile                  # Container definition
├── docker-compose.yml          # Multi-service orchestration
├── .env.example               # Environment variables template
├── .github/workflows/ci.yml   # GitHub Actions CI pipeline
└── README.md                   # This file
```

---

## Getting Started

### Prerequisites

- Python 3.9+
- pip

### Option 1: Run Backend Only

```bash
# Clone the repository
git clone https://github.com/vinaykumarpuli005/ai-financial-docs-saas.git
cd ai-financial-docs-saas

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r backend/requirements.txt

# Copy environment variables
cp .env.example .env

# Run the backend
uvicorn backend.app:app --reload --port 8000
```

Open http://localhost:8000/docs for interactive API documentation.

### Option 2: Run with Docker (Recommended)

```bash
# Clone the repository
git clone https://github.com/vinaykumarpuli005/ai-financial-docs-saas.git
cd ai-financial-docs-saas

# Copy environment variables
cp .env.example .env

# Build and run with docker-compose
docker-compose up --build

# The API will be available at http://localhost:8000
```

### Option 3: Run Frontend

Open `frontend/index.html` in your browser, or serve it locally:

```bash
# Using Python
cd frontend && python -m http.server 3000

# Then open http://localhost:3000 in your browser
```

---

## API Documentation

Once the server is running, visit:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

### Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API info |
| GET | `/health` | Health check (for monitoring) |
| GET | `/api/v1/info` | API version and features |
| POST | `/api/v1/documents/upload` | Upload & process financial document |
| GET | `/api/v1/documents/{id}` | Get document status & extracted data |

### Example Request (cURL)

```bash
curl -X POST "http://localhost:8000/api/v1/documents/upload" \
  -F "file=@invoice.pdf"
```

### Example Response

```json
{
  "document_id": "550e8400-e29b-41d4-a716-446655440000",
  "filename": "invoice.pdf",
  "status": "processed",
  "extracted_data": {
    "vendor": "Example Corp",
    "total_amount": 245.50,
    "date": "2024-01-15",
    "line_items": []
  },
  "processing_time": 1.5,
  "word_count": 0
}
```

---

## ML Integration

Your existing ML skills (PyTorch, TensorFlow, RAG, banking domain) integrate here:

### 1. Place your trained model

```
backend/models/model.pkl   # Your trained PyTorch/TensorFlow model
```

### 2. Implement inference in `model_template.py`

```python
from backend.models.model_template import FinancialDocumentModel

model = FinancialDocumentModel(model_path="./models/model.pkl")
model.load()
result = model.extract_fields("path/to/document.pdf")
```

### 3. Hook into the API

Update `backend/app.py` to call your actual model instead of mock data:

```python
from backend.models.model_template import FinancialDocumentModel

ml_model = FinancialDocumentModel()
ml_model.load()

# In upload_document route:
extracted_data = ml_model.extract_fields(str(file_path))
```

---

## Testing

Run the backend test suite:

```bash
cd backend
python -m pytest tests/ -v --cov=. --cov-report=html
```

View coverage report at `htmlcov/index.html`.

---

## CI/CD

GitHub Actions runs on every push and pull request:

1. **Test Backend** — Runs pytest with coverage
2. **Lint** — Runs flake8, black, and isort checks

To add deployment:
- Add a deploy job to `.github/workflows/ci.yml`
- Connect your GitHub to Render, Railway, AWS, or Heroku

---

## Project Highlights for Resume

- **End-to-end ML system** from data ingestion to API deployment
- **Full-stack experience** with FastAPI, SQLAlchemy, and modern frontend
- **Docker containerization** with multi-service orchestration
- **CI/CD pipeline** with automated testing and linting
- **Banking domain expertise** — aligned with fintech ML roles
- **Production-ready** code structure with tests, docs, and config

---

## Roadmap

- [ ] User authentication (JWT tokens)
- [ ] PostgreSQL migration (replace SQLite)
- [ ] Real-time processing with WebSockets
- [ ] Export to CSV/PDF
- [ ] Dashboard with charts (Recharts/D3)
- [ ] Batch document processing
- [ ] Model monitoring & drift detection
- [ ] Kubernetes deployment

---

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## License

MIT License. See LICENSE file for details.

---

## Author

**Vinay Kumar Puli**  
ML Engineer & Data Scientist  
📧 vinaykumarpuli005@gmail.com  
📱 +91 87907 68935  
🔗 https://github.com/vinaykumarpuli005  
🌐 https://vinaykumarpuli005.github.io/portfolio/

---

> Built with ❤️ for the fintech ML community. Star this repo if you found it useful!

.PHONY: install test lint run docker-build docker-up clean

# Install Python dependencies
install:
	pip install -r backend/requirements.txt
	pip install -r backend/requirements-dev.txt

# Run tests
test:
	cd backend && python -m pytest tests/ -v --cov=. --cov-report=html

# Run linters
lint:
	cd backend && flake8 app.py api/ db/ models/ --select=E9,F63,F7,F82 --show-source --statistics
	cd backend && isort --check-only --diff .
	cd backend && black --check .

# Run backend server
run:
	cd backend && uvicorn app:app --reload --port 8000

# Build Docker image
docker-build:
	docker-compose build

# Start with Docker Compose
docker-up:
	docker-compose up --build

# Clean up
clean:
	rm -rf backend/__pycache__ backend/*.egg-info
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true

# Help
help:
	@echo "Available targets:"
	@echo "  install      - Install Python dependencies"
	@echo "  test         - Run test suite"
	@echo "  lint         - Run code linters"
	@echo "  run          - Start backend development server"
	@echo "  docker-build - Build Docker image"
	@echo "  docker-up    - Start all services with Docker Compose"
	@echo "  clean        - Clean up cache files"
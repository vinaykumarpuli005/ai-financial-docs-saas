# Contributing to AI Financial Document Processor

Thank you for your interest in contributing! This project is part of a portfolio of ML Engineering work, but we welcome issues, suggestions, and pull requests.

## How to Contribute

### 1. Fork the Repository
Click the "Fork" button at the top right of the repository page.

### 2. Clone Your Fork
```bash
git clone https://github.com/vinaykumarpuli005/ai-financial-docs-saas.git
cd ai-financial-docs-saas
```

### 3. Create a Feature Branch
```bash
git checkout -b feature/your-feature-name
```

### 4. Make Your Changes
- Backend: `backend/` directory
- Frontend: `frontend/` directory
- Tests: `backend/tests/`

### 5. Run Tests
```bash
cd backend
pip install -r requirements.txt
python -m pytest tests/ -v
```

### 6. Commit and Push
```bash
git add .
git commit -m "feat: describe your change"
git push origin feature/your-feature-name
```

### 7. Open a Pull Request
Go to your fork on GitHub and click "Compare & pull request."

## Code Style

- Python: Follow PEP 8, use black formatting
- Commit messages: Use conventional commits (feat:, fix:, docs:, etc.)
- Add tests for new features
- Update README if changing features

## Issues

Report bugs or suggest features via GitHub Issues. Please include:
- Steps to reproduce (for bugs)
- Expected vs actual behavior
- Screenshots (for UI issues)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
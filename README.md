# 🛡️ PR-Gate: Automated Quality Assurance Pipeline

![CI Status](https://github.com/RenzoDTavares/PR-Gate/actions/workflows/ci.yml/badge.svg)
![Python Version](https://img.shields.io/badge/python-3.10%2B-blue)
![Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen)

## 📌 Overview
**PR-Gate** is a portfolio project designed to demonstrate advanced Quality Assurance and CI/CD practices. It simulates a realistic backend environment using **FastAPI** and strictly enforces code quality through automated checks. 

The core purpose of this repository is to showcase a **"Quality Gate"** (or PR Gate): a GitHub Actions workflow that automatically blocks any Pull Request that drops the test coverage below a strict **100% threshold**.

## 🚀 Tech Stack
- **API Framework:** FastAPI
- **Data Validation:** Pydantic
- **Test Automation:** Pytest
- **Coverage Analysis:** Pytest-cov
- **CI/CD:** GitHub Actions

## 🛑 How the Quality Gate Works
In a professional engineering environment, preventing regressions is critical. This project implements this philosophy:
1. A developer creates a new feature in a separate branch and opens a Pull Request to `main`.
2. GitHub Actions triggers the `ci.yml` workflow.
3. The environment is spun up, dependencies are installed, and `pytest --cov=app --cov-fail-under=100` is executed.
4. If the new code lacks testing or breaks existing features, the CI pipeline fails (`exit code 1`), and the repository's Branch Protection Rules **block the merge**.

## ⚙️ How to Run Locally

If you want to test the API and the coverage gate on your own machine, follow these steps:

### 1. Clone the repository
```bash
git clone [https://github.com/RenzoDTavares/PR-Gate.git](https://github.com/RenzoDTavares/PR-Gate.git)
cd PR-Gate
```

### 2. Set up the virtual environment
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Test Suite & Coverage Report
To see the Quality Gate in action locally:
```bash
pytest --cov=app --cov-report=term-missing --cov-fail-under=100
```
*Note: If you add code to `app/main.py` without writing the corresponding test in `tests/test_main.py`, this command will fail, simulating the CI block.*

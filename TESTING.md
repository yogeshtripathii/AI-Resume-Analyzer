# Testing Strategy - AI Resume Analyzer

This document outlines the strategy for verifying the functionality and reliability of the AI Resume Analyzer.

## 1. Unit Testing (Services)
Test individual logic modules in isolation.
- **File:** `tests/test_services.py`
- **Focus:** 
    - PDF text cleaning logic.
    - JSON file creation and retrieval (Database service).
    - AI prompt formatting.

## 2. Integration Testing (API)
Verify that the Flask routes correctly handle requests and interact with services.
- **File:** `tests/test_api.py`
- **Focus:**
    - API Endpoints: `/api/upload`, `/api/analyze`, `/api/dashboard/stats`.
    - Error Handling: Large files, invalid types, missing parameters.

## 3. Sample Data for Validation
Use these samples to manually test the AI's matching accuracy.

### Sample Resume (Python Developer)
> "Experienced Python Developer with 4 years in Flask and AWS. Expert in PostgreSQL and API design. Built a real-time chat app using WebSockets."

### Sample Job Description (Backend Engineer)
> "Looking for a Backend Engineer proficient in Python and Flask. Must have experience with cloud platforms (AWS/Azure) and SQL databases. Knowledge of real-time systems is a plus."

## 4. How to Run Tests
Ensure you have the virtual environment activated, then run:

```bash
# Run service tests
python -m unittest tests/test_services.py

# Run API tests
python -m unittest tests/test_api.py
```

## 5. Manual UI Testing
1. Upload a PDF resume.
2. Paste the sample JD above.
3. Click "Run Full AI Analysis".
4. Verify that:
    - The match score is high (>80%).
    - "Flask" and "AWS" appear in matching skills.
    - The summary correctly captures the 4 years of experience.

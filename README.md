# Smart Resume Screening System

## Overview

This project is an AI-powered resume screening system that:

- Accepts a Job Description
- Matches resumes against it
- Generates:
  - Match Score
  - Matched Skills
  - Missing Skills
  - Short Explanation

---

## Tech Stack

- Python
- FastAPI
- Scikit-learn
- TF-IDF
- Cosine Similarity

---

## Project Structure

smart-resume-screening/

│

├── app/

│   ├── main.py

│   ├── parser.py

│   ├── matcher.py

│

├── requirements.txt

├── README.md

---

## Installation

### Clone Repository

git clone <your_github_repo_url>

cd smart-resume-screening

---

### Install Dependencies

pip install -r requirements.txt

---

## Run Application

uvicorn app.main:app --reload

---

## API Documentation

Open:

http://127.0.0.1:8000/docs

---

## API Endpoint

### POST /match-resume

### Request Body

{
  "job_description": "Looking for Python, FastAPI, SQL and Machine Learning experience",
  "resume_text": "Experienced Python developer with FastAPI and SQL knowledge"
}

---

### Sample Response

{
  "match_score": 78.45,
  "matched_skills": [
    "python",
    "fastapi",
    "sql"
  ],
  "missing_skills": [
    "machine learning"
  ],
  "explanation": "The resume shows a moderate match with the job description."
}

---

## Approach

1. Extract skills from JD and resume using keyword matching.
2. Convert text into TF-IDF vectors.
3. Calculate cosine similarity between JD and resume.
4. Generate:
   - Match Score
   - Matched Skills
   - Missing Skills
   - Explanation
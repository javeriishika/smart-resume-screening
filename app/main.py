from fastapi import FastAPI
from pydantic import BaseModel
from app.parser import extract_skills, extract_experience
from app.matcher import calculate_match
from app.utils import clean_text

app = FastAPI(
    title="Smart Resume Screening System",
    description="AI Powered Resume Screening API",
    version="1.0.0"
)


class MatchRequest(BaseModel):
    job_description: str
    resume_text: str


@app.get("/")
def home():
    return {
        "message": "Smart Resume Screening System API is running"
    }


@app.post("/match-resume")
def match_resume(data: MatchRequest):

    jd_text = clean_text(data.job_description)
    resume_text = clean_text(data.resume_text)

    jd_skills = extract_skills(jd_text)
    resume_skills = extract_skills(resume_text)

    resume_experience = extract_experience(resume_text)

    result = calculate_match(
        jd=jd_text,
        resume=resume_text,
        jd_skills=jd_skills,
        resume_skills=resume_skills,
        experience=resume_experience
    )

    return result
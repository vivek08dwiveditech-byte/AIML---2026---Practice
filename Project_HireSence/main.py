from fastapi import FastAPI
from parser import ResumeScreener

app = FastAPI(title="HireSence Resume Screener API")
checker = ResumeScreener()

@app.get("/")
def home():
    return{"message":"HireSence API is running"}

@app.get("/check-resume")
def check_resume(resume_text: str, jd_text: str):
    return checker.evaluate(resume_text, jd_text)

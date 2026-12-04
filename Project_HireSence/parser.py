class ResumeScreener():
    def evaluate(self, resume_text:str, jd_text:str):
        skills = {"python", "fastapi","plsql","git","github","aws","machine learning","deep learning","genai","llm"}

        resume_found = {s for s in skills if s in resume_text.lower()}
        jd_found = {s for s in skills if s in jd_text.lower()}

        matched = resume_found & jd_found
        missing = jd_found - resume_found
        score = round(len(matched) / len(jd_found) * 100, 2)

        return {
            "score": score, 
            "matched": list(matched),
            "missing": list(missing)
        }

if __name__ == "__main__":
    checker = ResumeScreener()
    result = checker.evaluate(
        resume_text="I know Python,PlSql",
        jd_text="We need Python,Plsql"
    )
    print(result)

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="DevSkill AI Service")

class ReviewRequest(BaseModel):
    language: str
    code: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/review")
def review(req: ReviewRequest):
    # TODO: integrate LLMs and static analysis; return structured feedback
    return {
        "summary": "Stub review. Integrate OpenAI/Claude here.",
        "language": req.language,
        "issues": [],
        "suggestions": []
    }

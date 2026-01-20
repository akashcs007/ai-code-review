
from fastapi import FastAPI
from pydantic import BaseModel
from ast_analyzer import ASTAnalyzer
from llm_service import LLMService

app = FastAPI()
analyzer = ASTAnalyzer()
llm = None

class ReviewRequest(BaseModel):
    code: str
    api_key: str

@app.post("/review")
def review(req: ReviewRequest):
    global llm
    if llm is None:
        llm = LLMService(req.api_key)

    ast_info = analyzer.analyze(req.code)
    result = llm.review(req.code, ast_info)

    return {
        "ast": ast_info,
        "review": result
    }

@app.get("/health")
def health():
    return {"status": "ok"}

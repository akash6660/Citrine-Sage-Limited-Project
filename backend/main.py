from fastapi import FastAPI
from pydantic import BaseModel
from ai_engine import ask_ai, generate_summary

app = FastAPI()

class Query(BaseModel):
    question: str

@app.post("/ask")
def ask(query: Query):
    return {"answer": ask_ai(query.question)}

@app.get("/summary")
def summary():
    return {"summary": generate_summary()}

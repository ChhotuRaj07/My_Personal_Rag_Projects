from fastapi import FastAPI

from prompt import ask_llm, build_prompt
from retriever import retrieve

app = FastAPI()


@app.get("/ask")
def ask(question: str):
    chunks = retrieve(question)
    answer = ask_llm(build_prompt(question, chunks))
    sources = sorted({c["source"] for c in chunks})
    return {"answer": answer, "sources": sources}
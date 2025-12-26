from fastapi import FastAPI
from pydantic import BaseModel

from app.chain import chain_with_memory

app = FastAPI(title="Day 7 RAG AI Backend")

class ChatRequest(BaseModel):
    question: str
    session_id: str = "default"

@app.post("/chat")
def chat(req: ChatRequest):
    response = chain_with_memory.invoke(
        {"question": req.question},
        config={
            "configurable": {
                "session_id": req.session_id
            }
        }
    )

    return {
        "answer": response.content
    }

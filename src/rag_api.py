from fastapi import FastAPI
from pydantic import BaseModel
from vector_store import answer_question, store_vectors
app = FastAPI()
store_vectors()
class ChatRequest(BaseModel):
    question: str
class ChatResponse(BaseModel):
    answer: str
@app.post("/rag/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    answer = answer_question(req.question)
    return {"answer": answer}

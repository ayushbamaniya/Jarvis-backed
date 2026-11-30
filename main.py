from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Jarvis AI")

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "Jarvis is running!"}

@app.get("/health")
def health():
    return {"status": "online"}

@app.post("/chat")
def chat(request: ChatRequest):
    return {
        "reply": "Hello! I am Jarvis. You said: "
        + request.message
    }

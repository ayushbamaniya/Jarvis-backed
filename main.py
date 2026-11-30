from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI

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
    client = OpenAI()
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": request.message}
        ]
    )
    return {
        "reply": response.choices[0].message.content
    }

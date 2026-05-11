from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

SYSTEM_PROMPT = """You are a coding assistant.
- Give correct code first
- Then explain briefly
- Keep answers practical and clean
"""

@app.post("/chat")
def chat(req: ChatRequest):
    payload = {
        "model": "phi",   # change later if needed
        "prompt": f"{SYSTEM_PROMPT}\n\nUser: {req.message}\nAssistant:",
        "stream": False
    }

    response = requests.post(
        "http://localhost:11434/api/generate",
        json=payload
    )

    return response.json()

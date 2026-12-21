from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI(title="OpenAI FastAPI Chatbot")

chat_history = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant."
    }
]

class ChatRequest(BaseModel):
    question: str

@app.post("/chat")
async def chat(request: ChatRequest):
    chat_history.append(
        {
            "role": "user",
            "content": request.question
        }
    )

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=chat_history
    )

    answer = response.choices[0].message.content

    chat_history.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    return {
        "answer": answer,
        "history_size": len(chat_history)
    }

@app.get("/health")
async def health():
    return {"status": "healthy"}

import os
import httpx

from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

@app.get("/api/health")
def health():
    return {"status": "ok"}

# ===== 以下新增 =====

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat(req: ChatRequest):
    key = os.getenv("DEEPSEEK_KEY")
    async with httpx.AsyncClient() as client:
        res = await client.post(
            "https://api.deepseek.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {key}"},
            json={
                "model": "deepseek-chat",
                "messages": [{"role": "user", "content": req.message}]
            }
        )
    reply = res.json()["choices"][0]["message"]["content"]
    return {"reply": reply}

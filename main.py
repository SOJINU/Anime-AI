from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import os

app = FastAPI(title="Anime AI", description="An energetic anime-themed AI assistant")

# Load system prompt
SYSTEM_PROMPT_PATH = os.path.join(os.path.dirname(__file__), "..", "system_prompt.txt")
with open(SYSTEM_PROMPT_PATH, "r") as f:
    SYSTEM_PROMPT = f.read()


class ChatRequest(BaseModel):
    message: str
    history: list = []


@app.get("/")
def root():
    return {"status": "🔥 Anime AI is live and ready, nakama!", "model": "Anime AI v1.0"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/system-prompt")
def get_system_prompt():
    return {"system_prompt": SYSTEM_PROMPT}


@app.post("/chat")
async def chat(request: ChatRequest):
    """
    Main chat endpoint.
    Send your message and get an anime-powered response.
    The system_prompt is automatically prepended to all conversations.
    """
    return {
        "system_prompt": SYSTEM_PROMPT,
        "user_message": request.message,
        "history": request.history,
        "info": "Pass the system_prompt and messages to your LLM backend of choice (e.g., OpenAI, Anthropic, Ollama)."
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Request(BaseModel):
    topic: str
    style: str

@app.get("/")
def home():
    return {"status": "ShortForm AI backend running"}

@app.post("/generate")
def generate(req: Request):
    # MVP stub response (replace later with OpenAI + ElevenLabs + SD + FFmpeg)
    return {
        "video_url": "https://example.com/final.mp4",
        "topic": req.topic,
        "style": req.style
    }

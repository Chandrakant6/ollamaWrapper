
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

from app.ollama_client import stream_ollama


app = FastAPI(title="Ollama Wrapper API")

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/stream")
def stream_response(prompt: str, model: str = "mistral"):
    generator = stream_ollama(prompt, model)
    return StreamingResponse(generator,
        media_type = "text/plain"
        )

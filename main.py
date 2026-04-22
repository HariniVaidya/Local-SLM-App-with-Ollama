from fastapi import FastAPI
import requests

app = FastAPI()

@app.post("/chat")
def chat(prompt: str, model: str = "mistral"):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": model, "prompt": prompt, "stream": False}
    )
    return {"response": response.json()["response"]}
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL = "gemma4:latest"

def ask_llm(prompt):

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]
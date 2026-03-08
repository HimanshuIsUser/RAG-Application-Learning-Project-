import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def generate_answer(prompt: str):

    payload = {
        "model": "tinyllama",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    result = response.json()

    return result["response"]
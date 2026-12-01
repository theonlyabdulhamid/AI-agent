import os
import https
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"


def generate_answer(question, context):
    headers = {
        "Autorization": f"Bearer{GROQ_API_KEY}",
        "Context-Type": "application/json",
    }
    payload = {
        "model": "openai/gpt-oss-120b",
        "message": [
            {
                "role": "system",
                "context": (
                    "You are an AI reseach assistant. "
                    "Answer questions using only the provided context. "
                    "If the answer is not in the context, say so."
                ),
            },
            {
                "role":"user"
                "content": f"Context:\n{context}\n\nQuestion:\n{question}"
            }
        ],
        "temperature":0.3
    }
    response = httpx.post(
        GROQ_URL,
        headers=headers,
        json=payload,
        timeout=60
    )

    response.raise_for_status()

    result= response.json()

    return result["choices"][0]["message"]["content"]

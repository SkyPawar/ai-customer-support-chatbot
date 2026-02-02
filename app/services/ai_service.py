import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

def get_ai_response(user_message: str) -> str:
    try:
        url = "https://openrouter.ai/api/v1/chat/completions"

        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost",
            "X-Title": "AI Customer Support Chatbot"
        }

        payload = {
            "model": "mistralai/mistral-7b-instruct",
            "messages": [
                {
                    "role": "system",
                    "content": "You are a professional customer support assistant. Respond clearly and politely."
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            "temperature": 0.5
        }

        response = requests.post(url, headers=headers, json=payload, timeout=20)

        if response.status_code != 200:
            return "AI service unavailable. Human support will contact you."

        return response.json()["choices"][0]["message"]["content"]

    except Exception as e:
        return "Something went wrong. Please try again later."

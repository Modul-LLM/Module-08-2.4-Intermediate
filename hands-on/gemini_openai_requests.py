import os
import requests

header = {
    "Authorization": f"Bearer {os.getenv("API_KEY_LLM")}",
    "Content-Type": "application/json",
}

body = {
    "model": "gemini-2.0-flash",
    "messages": [
        {"role": "user", "content": "Siapa yang menemukan nasi uduk?"}
    ]
    }

endpoint = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"

response = requests.post(
    endpoint,
    json=body,
     headers=header
)

print(response.json()["choices"][0]["message"]["content"])

import os
import requests

header = {
    "x-goog-api-key": os.getenv("API_KEY_LLM"),
    "Content-Type": "application/json",
}

body = {"contents": [{"parts": [{"text": "Siapa yang menemukan nasi uduk?"}]}]}

endpoint = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"

response = requests.post(
    endpoint,
    json=body,
     headers=header
)
print(response.json())

print(response.json()["candidates"][0]["content"]["parts"][0]["text"])

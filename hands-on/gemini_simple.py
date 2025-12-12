import os
from google import genai


client = genai.Client(api_key=os.getenv("API_KEY_LLM"))

response = client.models.generate_content(
    model="gemini-2.5-flash", contents="Siapa yang menemukan nasi uduk?"
)
print(response.text)
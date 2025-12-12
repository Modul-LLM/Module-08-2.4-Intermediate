import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("API_KEY_LLM"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role": "system", "content": "Respond to user's queries in Indonesian. Use jaksel-style language. Output must be in plain text only, no formatting."},
        {
            "role": "user",
            "content": "Jelaskan padaku secara singkat, apa itu AI?"
        }
    ]
)

print(response.choices[0].message.content)

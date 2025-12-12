import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("API_KEY_LLM"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {
            "role": "user",
            "content": "Siapa yang menemukan nasi uduk?"
        }
    ],
    temperature=0.2
)

print(response.choices[0].message.content)

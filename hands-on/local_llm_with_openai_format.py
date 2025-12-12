from openai import OpenAI
import requests

## menggunakan library openai

client = OpenAI(
    api_key="123123123123",
    base_url="http://localhost:11434/v1"
)

response = client.chat.completions.create(
    # ganti dengan nama model yang tersimpan
    # cek dulu nama modelnya dengan perintah ollama ls
    model="qwen3-4b:latest",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {
            "role": "user",
            "content": "Siapa yang menemukan nasi uduk?"
        }
    ]
)

print(response.choices[0].message.content)

########################################################################################

## langsung mengirimkan request ke endpointnya

header = {
    "Authorization": "Bearer 123123123123",
    "Content-Type": "application/json",
}

body = {
    "model": "qwen3-4b:latest",
    "messages": [
        {"role": "user", "content": "Siapa yang menemukan nasi uduk?"}
    ]
    }

endpoint = "http://localhost:11434/v1/chat/completions"

response = requests.post(
    endpoint,
    json=body,
     headers=header
)

print(response.json()["choices"][0]["message"]["content"])

import os
from openai import OpenAI
from io import BytesIO
import base64


client = OpenAI(
    api_key=os.getenv("API_KEY_LLM"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

image_path = "samples/kota_tua.jpg"
buffered = BytesIO()
with open(image_path, "rb") as f:
    buffered.write(f.read())
img_str = base64.b64encode(buffered.getvalue()).decode() 
 
base64_url = f"data:image/jpeg;base64,{img_str}"

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {
            "role": "system",
            "content": "Respond to user's queries in Indonesian. Use jaksel-style language. Output must be in plain text only, no formatting.",
        },
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "Coba deskripsikan gambar apa ini, apa yang kamu lihat?",
                },
                {"type": "image_url", "image_url": {"url": base64_url}},
            ],
        },
    ],
)

print(response.choices[0].message.content)

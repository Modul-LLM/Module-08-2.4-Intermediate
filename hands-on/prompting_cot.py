import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("API_KEY_LLM"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {
            "role": "user",
            "content": (
                "Sebuah toko menjual 120 buku dalam satu minggu. "
                "Pada minggu berikutnya, penjualan meningkat sebesar 25%. "
                "Berapa banyak buku yang terjual pada minggu berikutnya? "
                "Mari kita selesaikan langkah demi langkah."
            )
        }
    ]
)

print(response.choices[0].message.content)

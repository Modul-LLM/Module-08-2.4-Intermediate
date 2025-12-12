import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("API_KEY_LLM"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

# zero shot, tidak diberi contoh
response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {
            "role": "system",
            "content": "Kamu adalah model klasifikasi sentimen. Jawablah hanya dengan: positif, negatif, atau netral.",
        },
        {"role": "user", "content": "Kalimat: Pelayanannya sangat cepat dan ramah."},
    ],
)

print("Jawaban 1:", response.choices[0].message.content)

# few shot, diberi beberapa contoh interaksi sebelumnya
response = client.chat.completions.create(
    model="gemini-2.0-flash",
    messages=[
        {
            "role": "system",
            "content": (
                "Kamu adalah model klasifikasi sentimen. "
                "Jawablah hanya dengan: positif, negatif, atau netral."
            ),
        },
        # Contoh 1
        {"role": "user", "content": "Kalimat: Makanannya luar biasa enak."},
        {"role": "assistant", "content": "positif"},
        # Contoh 2
        {"role": "user", "content": "Kalimat: Layanan lambat dan mengecewakan."},
        {"role": "assistant", "content": "negatif"},
        # Contoh 3
        {
            "role": "user",
            "content": "Kalimat: Pertunjukannya biasa saja, tidak terlalu menarik.",
        },
        {"role": "assistant", "content": "netral"},
        # Input baru
        {
            "role": "user",
            "content": "Kalimat: Produknya sesuai deskripsi dan cukup bermanfaat.",
        },
    ],
)

print("Jawaban 2:", response.choices[0].message["content"])

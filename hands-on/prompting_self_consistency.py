import os
import re
from collections import Counter

from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("API_KEY_LLM"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)


def ask_model():
    response = client.chat.completions.create(
        model="gemini-2.5-flash",
        temperature=0.8,            # penting untuk self-consistency
        messages=[
            {
                "role": "user",
                "content": (
                    "Sebuah toko menjual 80 roti. "
                    "Pada hari berikutnya penjualan meningkat 30%. "
                    "Berapa banyak roti yang terjual? "
                    "Tolong jelaskan langkahnya secara singkat."
                )
            }
        ]
    )
    return response.choices[0].message.content

# Generate 5 jawaban
samples = [ask_model() for _ in range(5)]

print("=== Semua Jawaban Model ===")
for i, s in enumerate(samples, 1):
    print(f"[{i}] {s}\n")

# Ekstrak angka akhir (sederhana, asumsi muncul angka)
def extract_number(text):
    nums = re.findall(r"\d+", text)
    return nums[-1] if nums else None

answers = [extract_number(s) for s in samples]

# Voting
counter = Counter(answers)
final_answer, count = counter.most_common(1)[0]

print(" === Hasil voting ===")
print(f"Jawaban mayoritas: {final_answer} (muncul {count} kali)")

import os
from jinja2 import Template
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("API_KEY_LLM"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

SYSTEM_PROMPT = """
Jawab pertanyaan user menggunakan bahasa indonesia gaul dengan gaya jakselian. 
Outputmu tidak perlu diberi formatting, cukup plain text saja.
"""

USER_PROMPT = Template("""
Berikut merupakan sejarah percakapan sebelumnya. Gunakan informasi ini untuk menjawab user.

{{history}}

{{user_message}}
""")

history = []

message1 = "Halo! namaku bobi. umurku 19 tahun. rumahku ada di jakarta."

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {
            "role": "user",
            "content": USER_PROMPT.render(history=history, user_message=message1)
        }
    ]
)


reply1 = response.choices[0].message.content
print(reply1)

history.append(f"USER: {message1}")
history.append(f"ASSISTANT: {reply1}")

message2 = "Siapa namaku? 6 tahun lagi, berapa umurku?"

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {
            "role": "user",
            "content": USER_PROMPT.render(history=history, user_message=message2)
        }
    ]
)


reply2 = response.choices[0].message.content
print(reply2)


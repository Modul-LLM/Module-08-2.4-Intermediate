import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

# 1. Initialize the model
llm = ChatOpenAI(
    model="gemini-2.5-flash",   # or any other chat model
    temperature=0.2,
    api_key=os.getenv("API_KEY_LLM"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# 2. Send a simple instruction
response = llm.invoke([
    SystemMessage(content="Respond to user's queries in Indonesian. Use jaksel-style language"),
    HumanMessage(content="Jelaskan padaku secara singkat, apa itu AI?")
])

# 3. Print the result
print(response.content)
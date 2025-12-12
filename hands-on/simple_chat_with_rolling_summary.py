from openai import OpenAI
import os


client = OpenAI(
    api_key=os.getenv("API_KEY_LLM"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

# bungkus dalam sebuah kelas agar mudah manajemennya
class ChatWithSummary:
    def __init__(self, model="gemini-2.5-flash", summary_interval=10):
        self.model = model
        # setiap kali chat sebanyak summary_interval,
        # kita lakukan summary
        # karena setiap percakapan ada 2 chat (user dan asisten)
        # artinya setiap 5 kali
        self.summary_interval = summary_interval
        self.messages = []
        self.summary = None
        self.message_count = 0
    
    # untuk tracking panjang sejarah
    # percakapan
    def add_message(self, role, content):
        self.messages.append({"role": role, "content": content})
        self.message_count += 1
    
    # untuk menghitung summary ketika diperlukan
    def get_summary(self):
        # kalau belum ada percakapan apapun
        if len(self.messages) < 2:
            return None
        
        # prompt sederhana untuk menyederhanakan sejarah percakapan
        # menjadi summary yang singkat
        summary_prompt = [
            {"role": "system", "content": "Summarize the following conversation concisely, capturing key points and context."},
            *self.messages,
            {"role": "user", "content": "Based on previous chat history, give me the summary."}
        ]
        
        response = client.chat.completions.create(
            model=self.model,
            messages=summary_prompt
        )
        return response.choices[0].message.content
    
    # logika pengecekan apakah perlu generate summary
    def should_summarize(self):
        return self.message_count >= self.summary_interval
    
    # logika untuk menghasilkan summary
    # kalau sejarah percakapan sudah terlalu banyak, buat summary,
    # lalu potong hanya percakapan terkini saja
    # sisanya dari summary
    def create_rolling_summary(self):
        
        print("\n[Membuat summary...]")
        self.summary = self.get_summary()
        
        # potong sejarah percakapan
        # karena informasinya sudah disimpan di
        # summary
        recent_messages = self.messages[-2:]
        self.messages = recent_messages
        # reset dari awal
        self.message_count = 0
        
        print(f"[Summary: {self.summary}]\n")
    
    # untuk mendapatkan konteks percakapan secara dinamis, disuntikkan melalui
    # system prompt dan sejarah percakapan sebelumnya
    def get_context(self):
        context = []
        
        if self.summary:
            context.append({
                "role": "system",
                "content": f"You are a helpful assistant. Answer in indonesian. Previous conversation summary: {self.summary}"
            })
        else:
            context.append({
                "role": "system",
                "content": "You are a helpful assistant. Answer in indonesian."
            })
        # masukan sejarah percakapan
        context.extend(self.messages)
        
        return context
    
    # metode / logika utama
    def chat(self, user_message):
        
        # setiap kali ada pesan, langsung masukkan ke sejarah percakapan
        self.add_message("user", user_message)
        
        response = client.chat.completions.create(
            model=self.model,
            # tidak perlu manual membuat messages lagi
            # karena sudah dihandle logikanya
            messages=self.get_context()
        )
        
        assistant_message = response.choices[0].message.content
        # respon asisten juga masuk sejarah percakapan
        self.add_message("assistant", assistant_message)
        
        # di akhir, menentukan apakah perlu summary
        if self.should_summarize():
            self.create_rolling_summary()
        
        return assistant_message


if __name__ == "__main__":
    chat = ChatWithSummary(,summary_interval=8)
    
    print("Silahkan berbincang dengan bot! ketik 'quit' atau 'exit' untuk berhenti.\n")
    
    while True:
        user_input = input("Anda: ")
        
        if user_input.lower() in ['quit', 'exit']:
            print("Sampai jumpa!")
            break
        
        response = chat.chat(user_input)
        print(f"Assisten: {response}\n")
        
        print(f"[Panjang sejarah percakapan: {len(chat.messages)}]")
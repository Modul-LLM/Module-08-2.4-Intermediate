# Hands on modul 2.4

## Petunjuk setup
### Setup environment variables
Hands on ini memerlukan setup environment variables. Copy file .env.example pada repository ini, lalu namakan sebagai .env. Kemudian isi `API_KEY_LLM` dengan API key Gemini yang sudah anda dapatkan sebelumnya.

Jika anda menggunakan uv, environment variable dalam .env bisa langsung dimasukkan saat script dijalankan sesuai cara di bawah.

Jika anda menggunakan pip, anda perlu menginstall library tambahan:
```sh
pip install python-dotenv
```

Lalu anda perlu menambahkan ini di awal setiap script:
```py
from dotenv import load_dotenv
load_dotenv()
```

### Rute 1: Menggunakan uv
Pastikan anda sudah menginstall uv. Silahkan ikuti petunjuk instalasinya pada [link ini](https://docs.astral.sh/uv/getting-started/installation/).

Pertama, buat sebuah environment uv dengan perintah
```sh
uv init
```

Kemudian anda bisa langsung install library yang dibutuhkan:
```sh
uv add datasets transformers trl trafilatura scrapy
```

Untuk menjalankan sebuah script:
```sh
uv run --env-file .env /path/ke/script.py
```
### Rute 2: Menggunakan pip
Pertama, buat sebuah virtual environment  dengan perintah
```sh
python -m venv env # akan membuat virtual environment yang disimpan dalam ./env
```

Kemudian anda perlu mengaktifkan virtual environment yang sudah dibuat.
```sh
# macos/linux
./env/scripts/activate
# windows
./env/Scripts/activate.bat
```

Kemudian anda bisa langsung install library yang dibutuhkan:
```
pip install openai google-genai langchain langchain-openai jinja2
```

Untuk menjalankan sebuah script (pastikan sudah mengaktifkan virtual environment):
```
python /path/ke/script.py
```

## Penjelasan kode yang tersedia
1. Contoh-contoh kode interaksi dasar dengan LLM
    - [gemini_simple.py](hands-on/gemini_simple.py) - Interaksi sederhana dengan LLM Gemini melalui library gemini
    - [gemini_requests.py](hands-on/gemini_requests.py) - Interaksi sederhana dengan LLM Gemini dengan memanggil API langsung
    - [gemini_openai_requests.py](hands-on/gemini_openai_requests.py) - Interaksi sederhana dengan LLM Gemini menggunaan API berformat OpenAI
    - [gemini_openai.py](hands-on/gemini_openai.py) - Menunjukkan kalau misal LLMnya punya API yang kompatibel dengan format OpenAI, bisa dipakai lewat library openai
    - [openai_simple.py](hands-on/openai_simple.py) - Contoh interaksi sederhana dengan gemini melalui library openAI (karena gemini punya format API yang kompatibel dengan openAI)
    - [local_llm_with_openai_format.py](hands-on/local_llm_with_openai_format.py) - Contoh interaksi sederhana dengan llm lokal yang mendukung API openAI (di contoh pakai ollama, tinggal sesuaikan base url dan nama model)
    - [openai_system.py](hands-on/openai_system.py) - Contoh yang menggunaan system prompt untuk mengubah gaya bahasa
    - [openai_image.py](hands-on/openai_image.py) - Contoh interaksi multimodal (input gmabar)
    - [openai_chat_history.py](hands-on/openai_chat_history.py) - State sederhana dalam bentuk chat history, langsung dimasukkan ke prompt
    - [openai_chat_history_messages.py](hands-on/openai_chat_history_messages.py) - Memasukkan sejarah percakapan melalui messages
2. Contoh-contoh kode langchain
    - [langchain_simple.py](hands-on/langchain_simple.py) - Contoh interaksi sederhana dengan LLM menggunakan langchain
    - [langchain_system.py](hands-on/langchain_system.py) - Contoh penggunaan system prompt
3. Berbagai contoh metode prompting
    - [prompting_zero_fewshot.py](hands-on/prompting_zero_fewshot.py) - Contoh zero-shot dan few-shot
    - [prompting_cot.py](hands-on/prompting_cot.py) - Contoh teknik prompting CoT
    - [prompting_self_consistency.py](hands-on/prompting_self_consistency.py) - Contoh prompting self-consistency
4. [jinja_template.py](./hands-on/jinja_template.py) - Kode berisi berbagai macam pendekatan string template dalam Python untuk membuat template prompt yang bisa diisi saat ingin dipakai dengan nilai yang ditentukan.
5. [simple_chat_with_rolling_summary.py](hands-on/simple_chat_with_rolling_summary.py) - Demonstrasi kompresi konteks sederhana

## Tantangan
- Dari berbagai contoh di atas, coba buat sebuah "diskusi" antar LLM.
- Anda beri topik awal, lalu setelahnya LLM hanya saling balas satu sama lain.
- Pakai saja LLM yang sama, tapi dibedakan system promptnya dan messages yang disimpan.
- Coba eksperimen, berikan system prompt untuk personality yang sama atau berlawanan. 

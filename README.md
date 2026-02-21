# 🤖 Digital Assistant (Django + OpenAI)

Digital Assistant adalah aplikasi berbasis web yang dibangun menggunakan Django dan terintegrasi dengan OpenAI API untuk menghasilkan AI summary dan interaksi berbasis teks.

Project ini dibuat sebagai eksplorasi pengembangan sistem AI assistant berbasis web menggunakan arsitektur backend Python.

---

## 🚀 Features

- 🔐 User authentication (Login / Register)
- 🧠 AI-powered text summarization
- 💬 Interactive assistant response
- 🗂 Structured Django project architecture
- 🔑 Environment variable based API security

---

## 🛠 Tech Stack

- Python 3.13
- Django
- OpenAI API
- HTML / CSS
- SQLite (default)
- Git & GitHub

---

## 📦 Installation Guide

### 1️⃣ Clone Repository

```bash
git clone https://github.com/USERNAME/digital-assistant.git
cd digital-assistant
```

### 2️⃣ Create Virtual Environment
python -m venv venv

Activate:

Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

### 3️⃣ Install Dependencies
pip install -r requirements.txt

Jika belum ada requirements.txt:
pip freeze > requirements.txt

### 🔐 Environment Variables

Buat file .env di root project:

OPENAI_API_KEY=your_openai_api_key_here

Pastikan .env sudah ada di .gitignore.

### ▶️ Run Development Server
python manage.py runserver

Buka:

http://127.0.0.1:8000

### 🗂 Project Structure
digital_assistant_py/
│
├── .env
├── .gitignore
├── config/
│   ├── manage.py
│   ├── settings.py
│   └── ...
├── venv/
└── README.md

### 🔒 Security Notice

API key tidak disimpan dalam source code

Semua credential menggunakan environment variables

__pycache__, .env, dan venv tidak di-track Git

### 📌 Future Improvements

Deployment (Render / Railway / VPS)

Chat history persistence

UI improvement

User-based AI interaction memory

Token usage tracking

### 👨‍💻 Author

Muhammad Husaini Rahmatulloh

### ⭐ Contributing

Pull request dipersilakan. Untuk perubahan besar, silakan buka issue terlebih dahulu untuk diskusi.

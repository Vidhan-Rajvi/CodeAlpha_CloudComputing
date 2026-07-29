<div align="center">

# 🤖 Dumby AI Chatbot — Task 4

### Premium AI Chatbot powered by Google Gemini

[![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat&logo=python)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0.3-black?style=flat&logo=flask)](https://flask.palletsprojects.com)
[![Gemini](https://img.shields.io/badge/Gemini-API-orange?style=flat&logo=google)](https://aistudio.google.com)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?style=flat&logo=bootstrap)](https://getbootstrap.com)

</div>

---

## 📌 About This Project

This is **Task 4** of the CodeAlpha Cloud Computing Internship — an AI-powered chatbot built using the **Google Gemini API** as the AI engine and **Flask** as the web framework. The chatbot features a premium glassmorphism UI, multi-turn conversation memory, voice input, text-to-speech output, and persistent chat history.

---

## 📸 Screenshots

### 🏠 Home / Chat Interface
![Home](screenshots/home.png)

### 💬 Chatting with AI
![Chatting](screenshots/chatting.png)

### 🌙 Dark Mode
![Dark Mode](screenshots/darkmode.png)

### 🎤 Voice Input
![Voice Input](screenshots/voiceinput.png)

---

## ✨ Features

### Core AI Features
- ✅ Google Gemini API Integration — State-of-the-art AI responses
- ✅ Multi-turn Conversation Memory — AI remembers full chat context
- ✅ Professional AI Persona — Custom system prompt for consistent behavior
- ✅ Markdown Formatting — Code blocks, bold, and lists rendered beautifully in chat

### Premium UI Features
- ✅ Glassmorphism Design — Modern frosted-glass visual style
- ✅ Dark & Light Mode — Toggle with one click
- ✅ Fully Responsive — Works on desktop, tablet, and mobile
- ✅ Sidebar Panel — Controls, history, and settings in one place

### Advanced Features
- ✅ Voice Input — Speak your message using the Web Speech API
- ✅ Text-to-Speech — AI reads responses aloud (toggleable)
- ✅ Typing Animation — Animated dots while AI is thinking
- ✅ Timestamps — Every message shows the send time
- ✅ Persistent History — Chat is saved to a JSON file on the server
- ✅ Delete Specific Messages — Remove individual entries from your history
- ✅ Clear Chat — Clears both UI and server-side history

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **AI Engine** | Google Gemini API |
| **Backend** | Python, Flask 3.0 |
| **Frontend** | HTML5, CSS3, Bootstrap 5.3, Vanilla JavaScript |
| **Voice** | Web Speech API (browser native) |
| **Storage** | JSON file (`chat_history.json`) |

---

## 📁 Project Structure

```
Dumby_AIChatbot/
│
├── app.py                  # Flask server & API routes
├── chatbot.py              # Gemini AI integration logic
├── requirements.txt        # Python dependencies
├── start_app.bat           # Auto-setup and run script (Windows)
├── setup.sh                # Setup script for Linux/Mac
├── render.yaml             # Render deployment config
├── chat_history.json       # Persistent chat storage
├── .env                    # Environment variables (API Key)
├── .gitignore
├── README.md
│
├── templates/
│   └── index.html          # Main chat interface
│
├── static/
│   ├── css/                # Custom stylesheets
│   └── js/                 # Client-side JavaScript
│
└── screenshots/
    ├── home.png
    ├── chatting.png
    ├── darkmode.png
    └── voiceinput.png
```

---

## 🚀 Installation & Setup

### Step 1 — Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux / Mac
python -m venv venv
source venv/bin/activate
```

### Step 2 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3 — Configure API Key
Create a `.env` file in the root directory and add your key:
```bash
GEMINI_API_KEY=your_actual_api_key_here
```

> 🔑 Get your free API key at [aistudio.google.com](https://aistudio.google.com)

### Step 4 — Run (or use `start_app.bat`)
```bash
python app.py
```

### Step 5 — Open in Browser
```
http://127.0.0.1:5000
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|---------|-------------|
| `GET` | `/` | Serves the chat UI |
| `POST` | `/chat` | Send message, get AI response |
| `GET` | `/history` | Fetch all chat history |
| `DELETE` | `/history/<entry_id>` | Delete a specific message from history |
| `GET`, `POST` | `/clear` | Clear chat history |
| `GET` | `/health` | Server health check |

---

## 👨‍💻 Author

**VIDHAN RAJVI** — CodeAlpha Cloud Computing Intern

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat&logo=linkedin)](https://linkedin.com/in/vidhan-rajvi05)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black?style=flat&logo=github)](https://github.com/Vidhan-Rajvi)

---

## 📜 License

Submitted as part of **CodeAlpha Cloud Computing Internship — Task 4: Making a Chatbot**

© 2026 Vidhan Rajvi — All Rights Reserved.
# 🌐 LinguaAI — AI Language Translator

A professional web-based language translator built with **Python Flask** and **deep-translator** (Google Translate — completely free, no API key needed!).

---

## 📁 Project Structure

```
translator/
├── app.py                  # Flask backend
├── requirements.txt        # Dependencies
├── templates/
│   └── index.html          # Main UI
└── static/
    ├── css/style.css       # Styles
    └── js/app.js           # Frontend logic
```

---

## 🚀 Setup & Run

### Step 1 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 2 — Run
```bash
python app.py
```

Open: **http://localhost:5000**

> No API key needed! deep-translator uses Google Translate for free.

---

## ✨ Features

- 🌍 Translate between 100+ languages
- 🔍 Auto language detection (langdetect)
- ⚡ Auto-translate as you type (debounced)
- 🔄 Swap source/target languages
- 📋 Copy translation to clipboard
- 🔊 Text-to-speech for both panels
- 📝 Translation history (last 10, stored in session)
- 💊 Quick language pills for fast switching
- 📱 Responsive design

---

## 🔧 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Main page |
| POST | `/translate` | Translate text |
| POST | `/detect` | Detect language |
| GET | `/history` | Get session history |
| POST | `/clear-history` | Clear history |
| GET | `/languages` | List all languages |

---

## 🎯 For Zoho Interview

**Explain it as:**
> "I built a full-stack language translation web app using Python Flask and the deep-translator library (which wraps Google Translate for free). It supports 100+ languages, features auto-detection with langdetect, real-time translation as the user types using debouncing, text-to-speech, and session-based translation history. The backend exposes a clean REST API consumed by vanilla JavaScript."

**Key concepts to explain:**
- REST API design (GET/POST routes in Flask)
- Debouncing (prevents excessive API calls)
- Session management in Flask
- Third-party library integration
- Async fetch API in JavaScript

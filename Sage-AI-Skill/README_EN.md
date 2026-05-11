# 🤖 Sage AI — Reading Companion & Book Recommendation Skill

> An AI assistant designed for deep reading, featuring 4 modes: **Antidote, Preference Discovery, Reading List Generation, and Reading Companion**.

---

## ✨ Core Features

### 💊 Antidote (思想解毒)
Finished a book and feel confused, anxious, or lost? Sage identifies your intellectual state and recommends a real "antidote book" that can hold you.

> 📖 Recommended:《The Myth of Sisyphus》— Albert Camus  
> 💊 Why it helps: Camus faces the absurd without flinching. The metaphor of Sisyphus pushing the rock tells you—after admitting meaninglessness, you can still live passionately.

### 🔍 Preference Discovery (Prefer)
Through conversation, Sage helps you discover what kinds of books truly suit you.

### 📋 Reading List Generation (List)
For any topic, Sage generates a progressive reading list from beginner to advanced.

### 📖 Reading Companion (Read)
Pick a book you're currently reading, and Sage discusses it with you deeply.

---

## 🏗️ Project Structure

```
sage-ai-skill/
├── frontend/               # Frontend (pure HTML/CSS/JS)
│   └── index.html
├── backend/                # Backend (FastAPI + Python)
│   ├── sage.py
│   └── requirements.txt
├── examples/               # Usage examples
│   ├── antidote-example.md
│   ├── list-example.md
│   └── read-example.md
├── README.md
├── README_EN.md
├── LICENSE
└── .gitignore
```

---

## 🚀 Quick Start

### Frontend Only (no backend needed)

```bash
# Open directly in browser
open frontend/index.html

# Or use a simple server
cd frontend
python -m http.server 8080
# Visit http://localhost:8080
```

> ⚠️ You need an Alibaba Cloud Qwen API Key (free tier available)

### Backend (FastAPI)

```bash
cd backend
pip install -r requirements.txt

# Set environment variable
export QWEN_API_KEY="sk-your-qwen-api-key"

# Start server
uvicorn sage:app --reload --port 8001
```

---

## ⚙️ Configuration

### Frontend (`frontend/index.html`)

```javascript
// Around line 20-23
const API_KEY = "your-qwen-api-key";
const BACKEND  = "http://127.0.0.1:8001";
```

### Backend (`backend/sage.py`)

```python
# Lines 41-42
API_KEY = "your-qwen-api-key"
MODEL   = "qwen-plus"   # or "qwen-turbo" (faster & cheaper)
```

> 🔑 Get Qwen API Key: https://dashscope.aliyun.com/

---

## 📡 API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/sage/conversations` | List conversations |
| `POST` | `/sage/conversations` | Create new conversation |
| `GET` | `/sage/conversations/{id}/messages` | Get messages |
| `POST` | `/sage/chat` | Send message (with history saving) |
| `DELETE` | `/sage/conversations/{id}` | Delete conversation |

---

## 💡 The "Antidote" Mechanism

This is Sage's core unique feature.

### How it works

1. User describes confusion/anxiety/lost feeling after reading a book
2. Sage identifies the **intellectual state** (e.g., nihilistic anxiety, existential crisis, loss of meaning)
3. Recommends a real **antidote book** that can "hold" this state
4. Explains why this book helps

### Recommendation format

```
📖 Recommended Book: 《Title》— Author
💊 Why it helps: [2-3 sentences explaining how this book can help the user]
```

### Why "Antidote"?

> Not just recommending "something light to relax"—but a book that truly supports you intellectually.  
> Just like detoxifying from poison, when your thinking is stuck, you need a book that can "catch" you.

---

## 📊 Mode Comparison

| Mode | Icon | Purpose | Best for |
|------|------|---------|----------|
| Antidote | 💊 | Recommend antidote books | Feeling confused/anxious/lost after reading |
| Preference | 🔍 | Discover reading preferences | Not sure what kind of books you like |
| Reading List | 📋 | Systematic reading roadmap | Want to deeply study a topic |
| Reading Companion | 📖 | Deep book discussion | Currently reading a book, want deep discussion |

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-------------|
| Frontend | Vanilla HTML + CSS + JavaScript (zero framework dependencies) |
| Backend | FastAPI + SQLAlchemy |
| AI Model | Alibaba Cloud Qwen (qwen-plus) |
| Database | SQLite / PostgreSQL |

---

## 🤝 Contributing

Issues and Pull Requests are welcome!

**Especially welcome:**
- New Sage modes (e.g., "Author Simulation Dialogue")
- README in more languages
- Better UI design
- Integration with other AI models

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

## 🙏 Acknowledgments

- Alibaba Cloud Qwen API for AI capabilities
- BookSphere (书境) project for inspiration

---

## 📮 Contact

Issues & suggestions welcome: https://github.com/[your-username]/sage-ai-skill/issues

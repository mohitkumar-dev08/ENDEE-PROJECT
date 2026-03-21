# 🧠 Endee AI Agent

<p align="center">
  <b>🚀 Intelligent AI Agent with Memory + Semantic Search + Local LLMs</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi"/>
  <img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB"/>
  <img src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama"/>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white"/>
</p>

---

## ✨ Overview

**Endee AI Agent** is a powerful full-stack AI system that combines:

* 🧠 Persistent Memory
* 🔍 Semantic Search
* 🤖 Local LLMs (via Ollama)
* ⚡ FastAPI Backend + React Frontend

👉 Designed to simulate **human-like intelligent conversations** with memory recall.

---

## 🚀 Features

### 🤖 Core AI Capabilities

* 🧠 **Persistent Memory** – Remembers user data across sessions
* 🔍 **Semantic Search** – Context-based intelligent retrieval
* 🤖 **LLM Powered** – Runs on Ollama (Llama2, TinyLlama, Mistral)
* ❓ **Smart Query Detection** – Understands intent automatically

---

### 🎨 Frontend (React + Vite)

* 💬 Modern Chat UI (like ChatGPT)
* ⚡ Real-time typing indicators
* 📂 Memory viewer panel
* 🎬 Smooth animations (Framer Motion)

---

### ⚙️ Backend (FastAPI)

* ⚡ High-performance REST API
* 📦 JSON-based memory storage
* 🔗 Ollama integration
* ❤️ Health monitoring endpoints

---

## 🏗️ Architecture

```text
Frontend (React)
     │
     ▼
Backend (FastAPI)
     │
     ├── Ollama (LLM)
     ├── Memory Manager
     ▼
memories.json
```

---

## 📦 Project Structure

```bash
endee-ai-agent/
│
├── backend/
│   ├── app/
│   ├── memory/
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   └── package.json
│
├── docker-compose.yml
└── README.md
```

---

## ⚡ Quick Start

### 1️⃣ Clone Repo

```bash
git clone https://github.com/mohitkumar-dev08/endee.git
cd endee
```

---

### 2️⃣ Backend Setup

```bash
cd backend

python -m venv venv
venv\Scripts\activate   # Windows

pip install -r requirements.txt

python -m uvicorn app.main:app --reload
```

---

### 3️⃣ Frontend Setup

```bash
cd frontend

npm install
npm run dev
```

---

### 4️⃣ (Optional) Setup Ollama

```bash
ollama pull llama2
# or
ollama pull tinyllama
```

---

## 🎯 Usage

| Action       | Example            |
| ------------ | ------------------ |
| Save Info    | "My name is Mohit" |
| Recall       | "What is my name?" |
| Location     | "Where do I live?" |
| Clear Memory | `/clear`           |

---

## 🧪 API Endpoints

| Method | Endpoint           | Description     |
| ------ | ------------------ | --------------- |
| GET    | /health            | Health check    |
| POST   | /api/chat          | Send message    |
| GET    | /api/memory/list   | Get memories    |
| POST   | /api/memory/clear  | Clear memory    |
| GET    | /api/memory/search | Semantic search |

📄 Docs: http://localhost:8000/docs

---

## 🐳 Docker Deployment

```bash
docker-compose up --build
```

Run in background:

```bash
docker-compose up -d
```

Stop:

```bash
docker-compose down
```

---

## 💻 Tech Stack

| Category | Tech                  |
| -------- | --------------------- |
| Backend  | FastAPI, Python       |
| Frontend | React, Vite, Tailwind |
| AI       | Ollama (LLMs)         |
| Storage  | JSON                  |
| DevOps   | Docker                |

---

## 🌟 Future Improvements

* 🔐 Authentication system
* ☁️ Cloud memory storage
* 🧠 Vector DB (FAISS / Pinecone)
* 📱 Mobile responsive UI

---

## 🤝 Contributing

```bash
git checkout -b feature/new-feature
git commit -m "Added new feature"
git push origin feature/new-feature
```

---

## 📄 License

MIT License

---

## 👨‍💻 Author

**Mohit Kumar**
🚀 Data Science & AI Enthusiast

---

<p align="center">
  Made with ❤️ | Endee AI Agent
</p>

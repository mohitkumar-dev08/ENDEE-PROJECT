\# 🧠 Endee AI Agent



\[!\[FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge\&logo=fastapi)](https://fastapi.tiangolo.com/)

\[!\[React](https://img.shields.io/badge/React-20232A?style=for-the-badge\&logo=react\&logoColor=61DAFB)](https://reactjs.org/)

\[!\[Ollama](https://img.shields.io/badge/Ollama-000000?style=for-the-badge\&logo=ollama\&logoColor=white)](https://ollama.ai/)



\*\*An intelligent AI Agent with persistent memory, semantic search, and Ollama integration for natural conversations.\*\*



\---



\## 📋 Table of Contents

\- \[✨ Features](#-features)

\- \[🏗️ Architecture](#️-architecture)

\- \[🚀 Quick Start](#-quick-start)

\- \[📦 Project Structure](#-project-structure)

\- \[🔧 Installation](#-installation)

\- \[🎯 Usage](#-usage)

\- \[🧪 API Endpoints](#-api-endpoints)

\- \[🐳 Docker Deployment](#-docker-deployment)

\- \[📄 License](#-license)



\---



\## ✨ Features



\### 🤖 Core Capabilities

\- \*\*Intelligent Conversations\*\* - Powered by Ollama (Llama2, TinyLlama, Mistral)

\- \*\*Persistent Memory\*\* - Remembers user information across sessions

\- \*\*Semantic Search\*\* - Intelligent memory retrieval based on context

\- \*\*Smart Question Detection\*\* - Automatically distinguishes between questions and statements



\### 🎨 Frontend Features

\- \*\*Modern Chat Interface\*\* - Clean, responsive UI with Tailwind CSS

\- \*\*Real-time Typing Indicators\*\* - Visual feedback during AI responses

\- \*\*Memory Panel\*\* - View stored memories and conversation history

\- \*\*Smooth Animations\*\* - Framer Motion powered transitions



\### ⚙️ Backend Features

\- \*\*RESTful API\*\* - FastAPI with automatic OpenAPI documentation

\- \*\*Memory Management\*\* - JSON-based persistent storage

\- \*\*Ollama Integration\*\* - Local LLM inference

\- \*\*Health Checks\*\* - Monitoring endpoints



\---



\## 🏗️ Architecture

┌─────────────────────────────────────────────────────────────┐

│ Frontend (React + Vite) │

│ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ │

│ │ Chat UI │ │ Memory Panel │ │ Sidebar │ │

│ └──────────────┘ └──────────────┘ └──────────────┘ │

└───────────────────────────┬─────────────────────────────────┘

│ HTTP

┌───────────────────────────▼─────────────────────────────────┐

│ Backend (FastAPI) │

│ ┌──────────────────────────────────────────────────────┐ │

│ │ AI Agent (Orchestrator) │ │

│ │ ┌────────────────┐ ┌──────────────────┐ │ │

│ │ │ Ollama │ │ Memory Manager │ │ │

│ │ │ Integration │◄────►│ (Facts Storage) │ │ │

│ │ └────────────────┘ └──────────────────┘ │ │

│ └──────────────────────────────────────────────────────┘ │

└─────────────────────────────────────────────────────────────┘

│

┌───────▼───────┐

│ memories.json│

└───────────────┘







\---



\## 🚀 Quick Start



\### Prerequisites

\- Python 3.9+

\- Node.js 18+

\- Ollama (optional, for AI responses)



\### 30-Second Setup



```bash

\# Clone the repository

git clone https://github.com/mohitkumar-dev08/ENDEE-PROJECT.git

cd ENDEE-PROJECT



\# Backend setup

cd backend

pip install -r requirements.txt

python -m uvicorn app.main:app --reload --port 8000



\# Frontend setup (new terminal)

cd frontend

npm install

npm run dev



🔧 Installation

1️⃣ Backend Setup

bash

cd backend



\# Create virtual environment (recommended)

python -m venv venv

\# On Windows: venv\\Scripts\\activate

\# On Mac/Linux: source venv/bin/activate



\# Install dependencies

pip install -r requirements.txt



\# Run the server

python -m uvicorn app.main:app --reload --port 8000

2️⃣ Frontend Setup

bash

cd frontend



\# Install dependencies

npm install



\# Run development server

npm run dev

3️⃣ Ollama Setup (Optional)

bash

\# Install Ollama from https://ollama.ai



\# Pull a model

ollama pull llama2

\# or smaller model:

ollama pull tinyllama

🎯 Usage

Basic Interaction Flow

Step	Example

Add Information	User: My name is Rahul → AI: ✅ Got it! I'll remember: My name is Rahul

Add More Info	User: I live in Mumbai and I love coding → AI: ✅ Got it! I'll remember: I live in Mumbai

Ask Question	User: What is my name? → AI: My name is Rahul

Ask Location	User: Where do I live? → AI: I live in Mumbai

Commands

Command	Description

/clear	Clear all memories

/memories	List all stored memories

what is my name?	Retrieve stored name

where do I live?	Retrieve stored location

API Testing

bash

\# Health check

curl http://localhost:8000/health



\# Send a message

curl -X POST http://localhost:8000/api/chat \\

&#x20; -H "Content-Type: application/json" \\

&#x20; -d '{"message":"My name is John"}'



\# Get all memories

curl http://localhost:8000/api/memory/list



\# Clear all memories

curl -X POST http://localhost:8000/api/memory/clear

🧪 API Endpoints

Method	Endpoint	Description

GET	/	Root endpoint - API info

GET	/health	Health check with agent stats

POST	/api/chat	Send message to AI agent

GET	/api/memory/list	List all stored memories

GET	/api/memory/search	Search memories by query

POST	/api/memory/clear	Clear all memories

GET	/api/memory/stats	Memory statistics

Interactive Documentation: http://localhost:8000/docs



🐳 Docker Deployment

Build and Run with Docker Compose

bash

\# Build and start all services

docker-compose up --build



\# Run in background

docker-compose up -d



\# Stop all services

docker-compose down

Individual Containers

bash

\# Backend only

docker build -t endee-backend ./backend

docker run -p 8000:8000 endee-backend



\# Frontend only

docker build -t endee-frontend ./frontend

docker run -p 5173:5173 endee-frontend

💻 Tech Stack

Category	Technology

Backend	FastAPI, Python 3.9+, Uvicorn

Frontend	React 18, Vite, Tailwind CSS

AI/ML	Ollama, Llama2/TinyLlama

Memory	JSON (local), Endee (optional)

Container	Docker, Docker Compose

🤝 Contributing

Fork the repository



Create feature branch: git checkout -b feature/amazing-feature



Commit changes: git commit -m 'Add amazing feature'



Push: git push origin feature/amazing-feature



Open a Pull Request



📄 License

This project is licensed under the MIT License.



🙏 Acknowledgments

FastAPI - Modern web framework



Ollama - Local LLM inference



React - UI library



Tailwind CSS - Utility-first CSS



Made with ❤️ by Mohit Kumar


# 🤖 AI Customer Support Chatbot (with Admin Ticket System)

A **production-grade AI customer support chatbot** built using **FastAPI**, **SQLAlchemy**, and **LLM APIs**, featuring **conversation memory, intelligent summarization, auto ticket creation**, and an **admin dashboard** to manage support tickets.

This project simulates a **real SaaS customer support system** like Zendesk / Freshdesk.

---

## 🚀 Key Features

### 🤖 AI Chatbot
- Real-time AI responses using LLM (OpenRouter / Groq compatible)
- Context-aware conversation handling
- Short-term memory (recent messages)
- Long-term memory via **AI summarization**

### 🧠 Intelligent Memory
- Conversation summarization to avoid token explosion
- Persistent memory across sessions
- Summary automatically updated every few messages

### 🎫 Ticket System
- Automatic ticket creation when AI confidence is low
- Rule-based confidence detection
- Persistent ticket storage

### 🧑‍💼 Admin Dashboard
- View all support tickets
- Ticket status management (open / closed / reopen)
- Real-time update from backend API

---

## 🧠 Tech Stack

- **Backend**: FastAPI, SQLAlchemy
- **Database**: SQLite
- **AI**: OpenRouter / LLM APIs
- **Frontend**: HTML, CSS, JavaScript
- **Architecture**: Clean service-based structure

---

## 📁 Project Structure

---

## ⚙️ How to Run the Project (Step-by-Step)

```bash
1️⃣ Clone Repository
git clone https://github.com/YOUR_USERNAME/ai-customer-support-chatbot.git
cd ai-customer-support-chatbot

Create Virtual Environment
python -m venv venv

Activate venv:
venv\Scripts\activate #For windows users

Install Dependencies:
pip install -r requirements.txt

---

2️⃣ Set Environment Variable (AI API Key)
Create .env file in root:
OPENROUTER_API_KEY=your_api_key_here  #Add this line in .env file and paste your API Key

3️⃣ Create Database & Tables
python create_tables.py

## This will create:
- users
- conversations
- conversation_summaries
- tickets

4️⃣ Run Backend Server
uvicorn app.main:app --reload

Test API in Swagger
API Docs → http://127.0.0.1:8000/docs

5️⃣ Run Frontend
open this URL in Browser frontend/index.html
for admin page frontend/admin.html
```

---

### 👨‍💻 Author
Sky Pawar
Software Developer


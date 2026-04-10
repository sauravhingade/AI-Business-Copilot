# 🤖 AI Business Copilot

An AI-powered assistant that helps analyze business data, answer queries, and provide insights using natural language.

---

## 🚀 Features

- 📊 Analyze sales and orders
- 🧠 Business insights generation
- 🔍 SQL query generation from natural language
- 📄 Policy Q&A using RAG
- 💬 Chat-based UI
- ⚡ FastAPI backend
- 🎨 Streamlit frontend

---

## 🛠️ Tech Stack

- Python
- FastAPI
- LangChain / LangGraph
- OpenAI
- Streamlit
- SQLite / SQL Database
- ChromaDB (Vector DB)

---

## 📁 Project Structure

backend/
agent/
tools/
rag/
frontend/
app.py
main.py


---

## ⚙️ Setup Instructions

### 1. Clone Repo

git clone <your-repo-url>
cd AI_Copilot


### 3. Install Requirements

pip install -r requirements.txt


### 4. Setup Environment Variables

Create `.env` file:
OPENAI_API_KEY=your_api_key    


---

## ▶️ Run Application

### Start Backend

uvicorn backend.api:app --reload


### Start Frontend

streamlit run frontend/app.py


---

## 🌍 Deployment

- Backend → Render
- Frontend → Streamlit Cloud


## 👨‍💻 Author

Saurav Hingade

# 📄 RAG Document Assistant

A **Retrieval-Augmented Generation (RAG)** based web application that allows users to **upload multiple PDF/DOCX files** and ask questions grounded strictly in the uploaded documents.

The application is **deployed on Render** and is suitable for demos, internships, and academic submissions.

---

## 🌐 Live Demo

👉 **UI:**  
https://your-render-url.onrender.com/ui

👉 **API Example:**  
https://your-render-url.onrender.com/ask?q=What+is+this+document+about

> Replace `your-render-url` with your actual Render service URL.

---

## 🚀 Features

- 📤 Upload **multiple PDF & DOCX files**
- 🧠 Retrieval-Augmented Generation (RAG)
- 🔍 Answers strictly based on uploaded documents
- 📌 **Source citations** for each answer
- 💬 Chat-style conversation interface
- ⌨️ Enter to send, Shift+Enter for new line
- ♻️ Clears old documents & embeddings on re-upload
- 🌐 Cloud deployed (Render)

---

## 🏗️ Tech Stack

### Backend
- **FastAPI**
- **LangChain (pinned stable versions)**
- **ChromaDB** (Vector Database)
- **Sentence-Transformers** (Embeddings)
- **OpenRouter API** (LLM access)

### Frontend
- HTML
- CSS (modern glassmorphic UI)
- Vanilla JavaScript

---

## 📁 Project Structure

```
RAG-System/
│
├── app/
│   ├── main.py          # FastAPI entry point
│   ├── rag.py           # RAG pipeline & ingestion logic
│   ├── llm.py           # OpenRouter LLM configuration
│   └── __init__.py
│
├── static/
│   ├── index.html       # UI
│   ├── style.css        # Styling
│   └── script.js        # Frontend logic
│
├── data/
│   └── uploads/         # Uploaded documents (ephemeral on Render)
│
├── chroma_db/           # Vector DB (rebuilt on upload)
├── requirements.txt
└── README.md
```

---

## 🧠 How the RAG System Works

```
User uploads documents
        ↓
PDF / DOCX text extraction
        ↓
Chunking (overlapping segments)
        ↓
Embeddings (Sentence-Transformers)
        ↓
ChromaDB vector storage
        ↓
Retriever + LLM (OpenRouter)
        ↓
Answer + source citations
```

---

## 🔄 Re-indexing Strategy

- On every new upload:
  - Old uploaded documents are deleted
  - Existing vector database is cleared
  - Fresh embeddings are created

✅ Prevents stale answers  
✅ Ensures deterministic responses  

---

## ⚙️ Local Setup (Optional)

### 1️⃣ Clone Repository
```bash
git clone <your-repo-url>
cd RAG-System
```

### 2️⃣ Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate    # Windows
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Environment Variables

Create `.env`:
```
OPENROUTER_API_KEY=your_openrouter_api_key
```

### 5️⃣ Run Locally
```bash
uvicorn app.main:app --reload
```

Open:
```
http://127.0.0.1:8000/ui
```

---

## 🌍 Deployment (Render)

This application is deployed using **Render Web Services**.

### Render Configuration
- **Runtime:** Python 3
- **Build Command:**
  ```bash
  pip install -r requirements.txt
  ```
- **Start Command:**
  ```bash
  uvicorn app.main:app --host 0.0.0.0 --port 10000
  ```

### Environment Variables (Render Dashboard)
```
OPENROUTER_API_KEY
```

---

## ⚠️ Notes on Render Free Tier

- Uploaded files are **temporary**
- App may **sleep when inactive**
- Suitable for demos and evaluation, not production SaaS

---

## 🚀 Future Enhancements

- User authentication
- Per-user document isolation
- Incremental indexing
- Streaming responses
- Persistent storage (AWS S3)
- Dockerized deployment

---

## 👨‍💻 Author

Krish Jain

## 📜 License

This project is intended for educational and demonstration purposes.

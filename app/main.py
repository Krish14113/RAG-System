from fastapi import FastAPI, UploadFile, File
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
import shutil
import os
from app.llm import llm
from typing import List

from app.rag import build_rag_from_folder

chat_history = []

load_dotenv()

app = FastAPI()

UPLOAD_DIR = os.path.join(os.getcwd(), "data", "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

qa = None  # no docs initially

@app.post("/upload")
def upload_files(files: List[UploadFile] = File(...)):
    if not files:
        return {"error": "No file uploaded"}

    saved_files = []

    for f in os.listdir(UPLOAD_DIR):
        os.remove(os.path.join(UPLOAD_DIR, f))

    for file in files:
        if not file.filename.endswith((".pdf", ".docx")):
            return {"error": "Only PDF and DOCX files allowed"}

        file_path = os.path.join(UPLOAD_DIR, file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        saved_files.append(file.filename)

    global qa
    qa = build_rag_from_folder(UPLOAD_DIR)

    

    return {
        "message": "Files uploaded and indexed successfully",
        "files": saved_files
    }


@app.get("/ask")
def ask(q: str):
    if qa is None:
        return {"answer": "No documents uploaded yet."}

    chat_history.append({"role": "user", "content": q})

    result = qa.invoke({"query": q})

    answer = result["result"]
    chat_history.append({"role": "assistant", "content": answer})

    sources = list(
        {os.path.basename(doc.metadata.get("source", "")) 
         for doc in result.get("source_documents", [])}
    )

    return {
        "answer": answer,
        "sources": sources,
        "history": chat_history
    }


# ✅ STATIC FILES — MUST BE AT THE END
app.mount("/ui", StaticFiles(directory="static", html=True), name="static")

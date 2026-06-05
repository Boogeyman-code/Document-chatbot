from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from werkzeug.utils import secure_filename

import shutil
import os

from rag_service import get_answer
from document_parser import extract_text_from_pdf
from chunker import create_chunks
from embeddings import generate_embeddings
from create_index import create_faiss_index

ALLOWED_EXTENSIONS = {".pdf"}

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    question: str

UPLOAD_FOLDER = "uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

os.makedirs(
    "data",
    exist_ok=True
)

os.makedirs(
    "vector_db",
    exist_ok=True
)

@app.get("/")
def home():
    return {
        "message": "Document AI Assistant Running"
    }

@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...)
):
    filename = secure_filename(file.filename)
    ext = os.path.splitext(filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    try:
        # Save Uploaded File
        file_path = os.path.join(
            UPLOAD_FOLDER,
            filename
        )

        with open(
            file_path,
            "wb"
        ) as buffer:
            shutil.copyfileobj(
                file.file,
                buffer
            )

        # Extract Text
        text = extract_text_from_pdf(
            file_path
        )

        # Save Extracted Text
        with open(
            "data/document.txt",
            "w",
            encoding="utf-8"
        ) as f:
            f.write(text)

        # Chunking
        chunks = create_chunks(text)

        # Embeddings
        generate_embeddings(chunks)

        # Create FAISS Index
        total_chunks = create_faiss_index()

        return {
            "status": "success",
            "message": "Document processed successfully",
            "filename": filename,
            "chunks": total_chunks
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


@app.post("/chat")
def chat(
    request: ChatRequest
):
    try:
        answer = get_answer(
            request.question
        )
        return {
            "answer": answer
        }
    except FileNotFoundError as e:
        return {
            "error": "Please upload a document first",
            "details": str(e)
        }
    except Exception as e:
        return {
            "error": "Error processing your question",
            "details": str(e)
        }


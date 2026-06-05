# 📄 Document AI Assistant

An AI-powered document intelligence application that lets you upload PDF documents and ask questions about their contents using a RAG (Retrieval Augmented Generation) pipeline.

---

## 🚀 Features

- 📤 Upload any PDF document
- 🤖 Ask questions in natural language
- 🔍 Semantic search using FAISS vector database
- 🧠 AI-powered answers using TinyLlama (via Ollama)
- ⚡ Fast response with relevant context retrieval
- 🖥️ Clean and modern chat UI

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React + Vite + Axios |
| Backend | FastAPI + Python |
| AI Model | TinyLlama (via Ollama) |
| Embeddings | all-MiniLM-L6-v2 (Sentence Transformers) |
| Vector DB | FAISS |
| PDF Parsing | PyMuPDF |

---

## 🧠 How It Works (RAG Pipeline)

```
PDF Upload
    ↓
Text Extraction (PyMuPDF)
    ↓
Chunking (500 char chunks with 100 overlap)
    ↓
Embeddings (all-MiniLM-L6-v2)
    ↓
FAISS Vector Index
    ↓
User Question → Embedding → FAISS Search → Top 3 Chunks
    ↓
Chunks + Question → TinyLlama → Answer
```

---

## 📦 Installation & Setup

### Prerequisites

- Python 3.10+
- Node.js 18+
- [Ollama](https://ollama.com) installed

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/document-chatbot.git
cd document-chatbot
```

### 2. Backend Setup

```bash
cd backend
python -m venv venv

# Windows
.\venv\Scripts\Activate.ps1

# Mac/Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Pull AI Model

```bash
ollama pull tinyllama
```

### 4. Frontend Setup

```bash
cd frontend
npm install
```

---

## ▶️ Running the App

### Start Ollama
```bash
ollama serve
```

### Start Backend (Terminal 1)
```bash
cd backend
.\venv\Scripts\Activate.ps1
uvicorn main:app --reload
```

### Start Frontend (Terminal 2)
```bash
cd frontend
npm run dev
```

Open [http://localhost:5173](http://localhost:5173) in your browser.

---

## 📁 Project Structure

```
document-chatbot/
├── backend/
│   ├── main.py           # FastAPI app & endpoints
│   ├── rag_service.py    # RAG pipeline & Ollama integration
│   ├── document_parser.py # PDF text extraction
│   ├── chunker.py        # Text chunking
│   ├── embeddings.py     # Sentence transformer embeddings
│   ├── create_index.py   # FAISS index creation
│   ├── retrieval.py      # CLI retrieval tool
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.jsx       # Main React component
│   │   └── App.css       # Styles
│   └── package.json
└── README.md
```

---

## 🔒 Security Features

- PDF-only file upload validation
- Secure filename sanitization
- Input length limiting
- CORS configured

---

## 📌 Usage

1. Open the app at `http://localhost:5173`
2. Upload a PDF using the sidebar
3. Wait for the document to be processed
4. Ask any question about the document in the chat
5. Use suggested queries for quick insights

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first.

---

## 📄 License

[MIT](https://choosealicense.com/licenses/mit/)

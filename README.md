# 📄 RAG PDF Chatbot using Groq + FAISS

A Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and chat with them using Large Language Models. The project uses local embeddings, FAISS vector search, and Groq LLMs to provide accurate answers grounded in the uploaded documents.

## 🚀 Features

* Upload and manage PDF documents
* Automatic PDF text extraction and chunking
* Local embedding generation using Sentence Transformers
* Fast semantic search with FAISS
* Groq-powered answer generation
* Streamlit-based interactive chat interface
* Source attribution for retrieved answers
* Fully local retrieval pipeline

---

## 🏗️ Architecture

```text
PDF Documents
      │
      ▼
Text Extraction (PyPDF)
      │
      ▼
Text Chunking
      │
      ▼
Sentence Transformers
(all-MiniLM-L6-v2)
      │
      ▼
Vector Embeddings
      │
      ▼
FAISS Vector Database
      │
      ▼
User Query
      │
      ▼
Semantic Search
      │
      ▼
Relevant Chunks Retrieved
      │
      ▼
Groq LLM
      │
      ▼
Final Answer
```

---

## 🛠️ Tech Stack

| Component      | Technology            |
| -------------- | --------------------- |
| Frontend       | Streamlit             |
| LLM            | Groq API              |
| Embeddings     | Sentence Transformers |
| Vector Search  | FAISS                 |
| PDF Processing | PyPDF                 |
| Language       | Python                |

---

## 📂 Project Structure

```text
rag-project/
│
├── app.py                # Streamlit UI
├── config.py             # Configuration and environment variables
├── ingest.py             # Builds FAISS index from PDFs
├── llm.py                # Groq API integration
├── pdf_loader.py         # PDF loading and chunking
├── rag_pipeline.py       # Retrieval-Augmented Generation pipeline
├── vector_store.py       # FAISS indexing and search
├── requirements.txt
├── .env.example
│
└── data/
    ├── pdfs/             # Uploaded PDF files
    └── index/            # FAISS index and chunk metadata
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd rag-project
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.3-70b-versatile
```

Get a free API key from:

https://console.groq.com/keys

---

## 📚 Indexing Documents

Place PDF files inside:

```text
data/pdfs/
```

Build the vector database:

```bash
python ingest.py
```

This will:

* Extract text from PDFs
* Split text into chunks
* Generate embeddings
* Store vectors in FAISS

---

## 💬 Run the Application

```bash
streamlit run app.py
```

Open the URL shown in your terminal.

---

## 🔍 How Retrieval Works

1. User asks a question.
2. Question is converted into an embedding.
3. FAISS performs semantic similarity search.
4. Top relevant chunks are retrieved.
5. Retrieved context is sent to Groq.
6. Groq generates an answer based only on the retrieved context.
7. Sources are displayed alongside the answer.

---

## 📈 Future Improvements

* Hybrid Search (Semantic + Keyword Search)
* Chat History Memory
* Multi-PDF Collections
* Metadata Filtering
* AWS Deployment
* User Authentication
* Conversation Summarization
* Pinecone/Qdrant Integration

---

## 🎯 Learning Outcomes

This project demonstrates:

* Retrieval-Augmented Generation (RAG)
* Embedding Models
* Vector Databases
* Semantic Search
* Prompt Engineering
* Streamlit Application Development
* LLM Integration using APIs

---

## 👨‍💻 Author

Puli Tejaswi

Built as a practical RAG application using Groq, FAISS, Sentence Transformers, and Streamlit.

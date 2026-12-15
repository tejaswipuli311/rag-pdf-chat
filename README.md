# 📄 RAG PDF Chatbot using Groq + FAISS

A Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and chat with them using Large Language Models. The project uses local embeddings, FAISS vector search, and Groq LLMs to provide accurate answers grounded in the uploaded documents.

## 🌐 Live Demo

[Open the app](https://rag-pdf-chat-project.streamlit.app/)

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://rag-pdf-chat-project.streamlit.app/)

> The app may take a minute to wake up if it has been idle.

## 🚀 Features

* Upload and manage PDF documents
* Automatic PDF text extraction and chunking
* Local embedding generation using Sentence Transformers
* Fast semantic search with FAISS
* Groq-powered answer generation
* Streamlit-based interactive chat interface
* Source attribution for retrieved answers
* Fully local retrieval pipeline (only answer generation calls the Groq API)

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
| Language       | Python 3.11           |

---

## 📂 Project Structure

```text
rag-pdf-chat/
│
├── app.py                # Streamlit UI
├── config.py             # Configuration and environment variables
├── ingest.py             # Builds FAISS index from PDFs
├── llm.py                # Groq API integration
├── pdf_loader.py         # PDF loading and chunking
├── rag_pipeline.py       # Retrieval-Augmented Generation pipeline
├── vector_store.py       # FAISS indexing and search
├── requirements.txt
│
└── data/
    ├── pdfs/             # Uploaded PDF files
    └── index/            # FAISS index and chunk metadata
```

---

## ⚙️ Configuration

| Setting         | Value              |
| --------------- | ------------------ |
| Embedding model | all-MiniLM-L6-v2   |
| Chunk size      | 800 characters     |
| Chunk overlap   | 100 characters     |
| Top K retrieval | 4 chunks           |
| LLM provider    | Groq               |

These values can be changed in `config.py`.

---

## 💻 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/tejaswipuli311/rag-pdf-chat.git
cd rag-pdf-chat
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

Create a `.env` file in the project root (this file is ignored by Git and must never be uploaded).

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

`GROQ_MODEL` is optional. You can use any model available on your Groq account, for example `llama-3.3-70b-versatile`.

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

You can also upload PDFs and rebuild the index from the app sidebar.

---

## 💬 Run the Application

```bash
python -m streamlit run app.py
```

Open the URL shown in your terminal (usually http://localhost:8501).

---

## ☁️ Deployment (Streamlit Community Cloud)

1. Push the project to GitHub (make sure `.env` is not included).
2. Go to [share.streamlit.io](https://share.streamlit.io) and create a new app from this repository.
3. Set the branch to `main` and the main file path to `app.py`. Choose Python 3.11.
4. In **Advanced settings → Secrets**, add:

```toml
GROQ_API_KEY = "your_groq_api_key"
GROQ_MODEL = "openai/gpt-oss-20b"
```

5. Click **Deploy**.

**Note:** files uploaded through the app on the cloud are temporary and are lost when the app restarts. The documents and index committed in `data/` are used as the starting knowledge base.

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
* Cloud Deployment with Streamlit Community Cloud

---

## 👨‍💻 Author

**Puli Tejaswi**

* GitHub: [tejaswipuli311](https://github.com/tejaswipuli311)

Built as a practical RAG application using Groq, FAISS, Sentence Transformers, and Streamlit.

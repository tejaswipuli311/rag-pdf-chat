"""
Central place for settings. Every other file imports from here instead of
re-reading environment variables or hardcoding paths/numbers.
"""
import os
from dotenv import load_dotenv

load_dotenv()  # reads variables from a local .env file if present


def get_secret(name: str, default=None):
    """
    Look for a setting in this order:
    1. Environment variable / local .env file (your normal local setup)
    2. Streamlit Secrets (used when deployed on Streamlit Cloud)
    3. The default value
    """
    value = os.getenv(name)
    if value:
        return value
    try:
        import streamlit as st
        return st.secrets.get(name, default)
    except Exception:
        # Streamlit not installed, or no secrets file (e.g. running locally
        # or from a plain script like ingest.py) - just use the default.
        return default


GROQ_API_KEY = get_secret("GROQ_API_KEY")
GROQ_MODEL = get_secret("GROQ_MODEL", "llama-3.3-70b-versatile")

# Embedding model - runs locally via sentence-transformers, no API cost.
# 384-dimension vectors, small (~80MB), good quality for general text.
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# Folders
PDF_DIR = "data/pdfs"
INDEX_DIR = "data/index"
INDEX_FILE = os.path.join(INDEX_DIR, "faiss.index")
CHUNKS_FILE = os.path.join(INDEX_DIR, "chunks.pkl")

# Chunking
CHUNK_SIZE = 800       # characters per chunk
CHUNK_OVERLAP = 100    # overlap between consecutive chunks

# Retrieval
TOP_K = 4               # how many chunks to retrieve per question


def require_groq_key() -> None:
    """Call this before any LLM call so the error is clear, not a cryptic 401."""
    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY is not set. Locally: copy .env.example to .env and add "
            "your key from https://console.groq.com/keys. On Streamlit Cloud: "
            "add GROQ_API_KEY in the app's Secrets settings."
        )
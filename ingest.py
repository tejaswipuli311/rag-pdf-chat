"""
Run this once (or whenever you add new PDFs):

    python ingest.py

It reads every PDF in data/pdfs, chunks the text, embeds it, and saves a
FAISS index in data/index/. app.py and rag_pipeline.py just read that index -
they never touch the raw PDFs directly.
"""
from pdf_loader import load_and_chunk_pdfs
from vector_store import build_index

if __name__ == "__main__":
    records = load_and_chunk_pdfs()
    print(f"\nTotal chunks across all PDFs: {len(records)}")
    build_index(records)
    print("\nDone. You can now run: streamlit run app.py")

"""
Step 1 of the pipeline: turn PDF files into a list of overlapping text chunks.

Why chunk at all? Embedding models and LLM context windows both work better
on small, focused pieces of text rather than one giant blob per document.
Overlap keeps a sentence that got cut in half from losing its context.
"""
import os
from pypdf import PdfReader

from config import PDF_DIR, CHUNK_SIZE, CHUNK_OVERLAP


def extract_text_from_pdf(filepath: str) -> str:
    """Read every page of a PDF and join the text together."""
    reader = PdfReader(filepath)
    pages_text = []
    for page in reader.pages:
        text = page.extract_text() or ""
        pages_text.append(text)
    return "\n".join(pages_text)


def chunk_text(text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> list[str]:
    """Split text into overlapping fixed-size chunks."""
    text = text.replace("\n", " ").strip()
    if not text:
        return []

    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        start += chunk_size - overlap  # step forward, but re-cover the overlap region
    return chunks


def load_and_chunk_pdfs(pdf_dir: str = PDF_DIR) -> list[dict]:
    """
    Process every PDF in pdf_dir and return a list of chunk records:
    [{"text": "...", "source": "filename.pdf", "chunk_id": 0}, ...]
    """
    if not os.path.isdir(pdf_dir):
        raise FileNotFoundError(f"No such folder: {pdf_dir}")

    pdf_files = [f for f in os.listdir(pdf_dir) if f.lower().endswith(".pdf")]
    if not pdf_files:
        raise FileNotFoundError(f"No PDF files found in {pdf_dir}. Add some PDFs first.")

    records = []
    for filename in pdf_files:
        filepath = os.path.join(pdf_dir, filename)
        print(f"Reading {filename} ...")
        text = extract_text_from_pdf(filepath)
        chunks = chunk_text(text)
        print(f"  -> {len(chunks)} chunks")
        for i, chunk in enumerate(chunks):
            records.append({"text": chunk, "source": filename, "chunk_id": i})

    return records

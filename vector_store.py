"""
Step 2 of the pipeline: turn text chunks into vectors (embeddings) and store
them in a FAISS index so we can later find the chunks most similar to a
question. Everything here runs locally - no API calls, no cost.
"""
import os
import pickle

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

from config import EMBEDDING_MODEL, INDEX_FILE, CHUNKS_FILE, INDEX_DIR, TOP_K

_model = None  # loaded lazily so importing this file is fast


def get_embedder() -> SentenceTransformer:
    global _model
    if _model is None:
        print(f"Loading embedding model: {EMBEDDING_MODEL} (first run downloads it)")
        _model = SentenceTransformer(EMBEDDING_MODEL)
    return _model


def embed_texts(texts: list[str]) -> np.ndarray:
    """Convert a list of strings into a 2D array of vectors."""
    embedder = get_embedder()
    vectors = embedder.encode(texts, show_progress_bar=True, normalize_embeddings=True)
    return np.array(vectors, dtype="float32")


def build_index(records: list[dict]) -> None:
    """
    Embed every chunk and save a FAISS index + the original chunk records to disk.
    records: [{"text": ..., "source": ..., "chunk_id": ...}, ...]
    """
    os.makedirs(INDEX_DIR, exist_ok=True)

    texts = [r["text"] for r in records]
    vectors = embed_texts(texts)

    dimension = vectors.shape[1]
    # Inner product on normalized vectors = cosine similarity. Simple and fast
    # for project-sized datasets (thousands of chunks).
    index = faiss.IndexFlatIP(dimension)
    index.add(vectors)

    faiss.write_index(index, INDEX_FILE)
    with open(CHUNKS_FILE, "wb") as f:
        pickle.dump(records, f)

    print(f"Saved index with {index.ntotal} vectors to {INDEX_FILE}")


def load_index() -> tuple[faiss.Index, list[dict]]:
    if not os.path.exists(INDEX_FILE) or not os.path.exists(CHUNKS_FILE):
        raise FileNotFoundError(
            "No index found. Run `python ingest.py` first to build one from your PDFs."
        )
    index = faiss.read_index(INDEX_FILE)
    with open(CHUNKS_FILE, "rb") as f:
        records = pickle.load(f)
    return index, records


def search(query: str, top_k: int = TOP_K) -> list[dict]:
    """Return the top_k chunk records most similar to the query."""
    index, records = load_index()
    query_vector = embed_texts([query])
    scores, indices = index.search(query_vector, top_k)

    results = []
    for score, idx in zip(scores[0], indices[0]):
        if idx == -1:
            continue
        record = records[idx].copy()
        record["score"] = float(score)
        results.append(record)
    return results

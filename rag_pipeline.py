"""
Step 3 of the pipeline: the actual "retrieval-augmented generation" step.
Given a question, find the most relevant chunks, stitch them into a context
block, and ask Groq to answer using only that context.
"""
from vector_store import search
from llm import generate_answer
from config import TOP_K


def answer_question(question: str, top_k: int = TOP_K) -> dict:
    """
    Returns:
        {
            "answer": "...",
            "sources": [{"source": "file.pdf", "chunk_id": 0, "score": 0.83}, ...]
        }
    """
    retrieved = search(question, top_k=top_k)

    if not retrieved:
        return {"answer": "I couldn't find anything relevant in the documents.", "sources": []}

    context = "\n\n---\n\n".join(
        f"[{r['source']}]\n{r['text']}" for r in retrieved
    )

    answer = generate_answer(question, context)

    sources = [
        {"source": r["source"], "chunk_id": r["chunk_id"], "score": round(r["score"], 3)}
        for r in retrieved
    ]
    return {"answer": answer, "sources": sources}

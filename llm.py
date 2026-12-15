"""
Thin wrapper around the Groq API so the rest of the app doesn't need to know
about message formats or client setup.
"""
from groq import Groq

from config import GROQ_API_KEY, GROQ_MODEL, require_groq_key

_client = None


def get_client() -> Groq:
    global _client
    if _client is None:
        require_groq_key()
        _client = Groq(api_key=GROQ_API_KEY)
    return _client


def generate_answer(question: str, context: str) -> str:
    """Send the retrieved context + question to Groq and return the answer text."""
    client = get_client()

    system_prompt = (
        "You are a helpful assistant that answers questions using ONLY the "
        "provided context. If the answer isn't in the context, say you don't "
        "know instead of guessing. Keep answers concise and cite which "
        "source file each fact comes from when possible."
    )

    user_prompt = f"Context:\n{context}\n\nQuestion: {question}"

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.2,
        max_tokens=1024,
    )
    return response.choices[0].message.content

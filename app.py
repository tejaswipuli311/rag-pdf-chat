"""
Run with:

    streamlit run app.py

Lets you upload PDFs (saved into data/pdfs), build/rebuild the index, and
chat with your documents using Groq.
"""
import os

import streamlit as st

from config import PDF_DIR
from pdf_loader import load_and_chunk_pdfs
from vector_store import build_index
from rag_pipeline import answer_question

st.set_page_config(page_title="RAG over your PDFs", page_icon="📄")
st.title("Chat with your PDFs")

os.makedirs(PDF_DIR, exist_ok=True)

# --- Sidebar: upload + index management ---
with st.sidebar:
    st.header("1. Add documents")
    uploaded_files = st.file_uploader(
        "Upload PDF files", type="pdf", accept_multiple_files=True
    )
    if uploaded_files:
        for file in uploaded_files:
            save_path = os.path.join(PDF_DIR, file.name)
            with open(save_path, "wb") as f:
                f.write(file.getbuffer())
        st.success(f"Saved {len(uploaded_files)} file(s) to {PDF_DIR}")

    st.header("2. Build the index")
    if st.button("Rebuild index from all PDFs"):
        existing_pdfs = [f for f in os.listdir(PDF_DIR) if f.lower().endswith(".pdf")]
        if not existing_pdfs:
            st.error("No PDFs found yet - upload some first.")
        else:
            with st.spinner("Reading, chunking, and embedding PDFs..."):
                records = load_and_chunk_pdfs()
                build_index(records)
            st.success(f"Index built from {len(existing_pdfs)} PDF(s).")

# --- Main: chat interface ---
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

question = st.chat_input("Ask a question about your documents")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Searching documents and asking Groq..."):
                result = answer_question(question)
            st.write(result["answer"])
            if result["sources"]:
                with st.expander("Sources"):
                    for s in result["sources"]:
                        st.write(f"- {s['source']} (chunk {s['chunk_id']}, score {s['score']})")
            st.session_state.messages.append({"role": "assistant", "content": result["answer"]})
        except FileNotFoundError as e:
            st.error(str(e))
        except ValueError as e:
            st.error(str(e))

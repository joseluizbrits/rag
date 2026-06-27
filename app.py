import os
import tempfile
import streamlit as st
from src.ingest import load_pdf, split_documents


st.set_page_config(
    page_title="AI Knowledge Assistant",
    page_icon="🤖"
)

st.title("🤖 AI Knowledge Assistant")

st.write(
    "Faça upload de um PDF para criar uma base de conhecimento."
)

uploaded_file = st.file_uploader("Selecione um PDF", type=["pdf"])

if uploaded_file:

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ) as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        pdf_path = tmp_file.name

    with st.spinner("Lendo documento..."):
        documents = load_pdf(pdf_path)

    with st.spinner("Dividindo em chunks..."):
        chunks = split_documents(documents)

    st.write(f"Chunks criados: {len(chunks)}")

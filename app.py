import streamlit as st
from src.ingest import read_pdf, chunk_text

st.set_page_config(
    page_title="AI Knowledge Assistant",
    page_icon="🤖"
)

st.title("🤖 AI Knowledge Assistant")

st.write(
    """
    Faça upload de documentos e converse com eles utilizando IA.
    """
)

uploaded_file = st.file_uploader(
    "Envie um PDF",
    type=["pdf"]
)

if uploaded_file:
    text = read_pdf(uploaded_file)

    st.write("Primeiros caracteres:")
    st.text(text[:1000])

    chunks = chunk_text(text)

    st.write("Quantidade de chunks:")
    st.write(len(chunks))

    st.write("Primeiro chunk:")
    st.code(chunks[0])

    st.write("Segundo chunk:")
    st.code(chunks[1])

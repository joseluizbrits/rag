import os
import tempfile
import time

import streamlit as st

from src.ingest import load_pdf, split_documents
from src.vector_store import build_vector_store

st.set_page_config(page_title="AI Knowledge Assistant", page_icon="🤖")

st.title("🤖 AI Knowledge Assistant")
st.write("Envie um PDF para criar uma base de conhecimento.")


if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

uploaded_file = st.file_uploader("Escolha um PDF", type="pdf")

if uploaded_file is not None and st.session_state.vector_store is None:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        pdf_path = tmp_file.name

    with st.spinner("Lendo PDF..."):
        documents = load_pdf(pdf_path)

    with st.spinner("Dividindo documento..."):
        chunks = split_documents(documents)

    with st.spinner("Gerando embeddings..."):
        vector_store = build_vector_store(chunks)

    st.session_state.vector_store = vector_store

    os.remove(pdf_path)

    success = st.success("Documento indexado com sucesso!")

    time.sleep(2)

    success.empty()

if st.session_state.vector_store is not None:
    question = st.text_input("Faça uma pergunta sobre o documento")

    if question:
        retriever = st.session_state.vector_store.as_retriever(
            search_kwargs={
                "k": 3
            }
        )

        documents = retriever.invoke(question)

        st.subheader("Trechos encontrados")

        for doc in documents:
            st.markdown(f"**Página {doc.metadata.get('page', '?')}**")
            st.write(doc.page_content)
            st.divider()

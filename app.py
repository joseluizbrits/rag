import time

import streamlit as st

from src.ingest import process_pdf
from src.retriever import search

st.set_page_config(page_title="AI Knowledge Assistant", page_icon="🤖")

st.title("🤖 AI Knowledge Assistant")
st.write("Envie um PDF para criar uma base de conhecimento.")

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "success_time" not in st.session_state:
    st.session_state.success_time = None

uploaded_file = st.file_uploader("Escolha um PDF", type="pdf")

if uploaded_file and st.session_state.vector_store is None:
    with st.spinner("Processando documento..."):
        st.session_state.vector_store = process_pdf(uploaded_file)

    st.session_state.success_time = time.time()

if st.session_state.success_time:
    if time.time() - st.session_state.success_time < 3:
        st.success("Documento indexado com sucesso!")

if st.session_state.vector_store:
    question = st.chat_input("Faça uma pergunta sobre o documento")

    if question:
        with st.spinner("Buscando resposta..."):
            docs = search(st.session_state.vector_store, question)

        st.subheader("Trechos encontrados")

        for doc in docs:
            st.markdown(f"**Página {doc.metadata.get('page', '?')}**")
            st.write(doc.page_content)
            st.divider()

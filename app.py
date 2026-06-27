import time

import streamlit as st

from src.ingest import process_pdf
from src.retriever import search
from src.chat import answer


st.set_page_config(page_title="AI Knowledge Assistant", page_icon="🤖")

st.title("🤖 AI Knowledge Assistant")
st.write("Envie um PDF e converse com ele utilizando IA.")


if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "uploaded_filename" not in st.session_state:
    st.session_state.uploaded_filename = None

if "success_time" not in st.session_state:
    st.session_state.success_time = None

if "messages" not in st.session_state:
    st.session_state.messages = []

uploaded_file = st.file_uploader("Escolha um PDF", type=["pdf"])

if uploaded_file is not None:
    if uploaded_file.name != st.session_state.uploaded_filename:
        with st.spinner("Processando documento..."):
            st.session_state.vector_store = process_pdf(uploaded_file)

        st.session_state.uploaded_filename = uploaded_file.name
        st.session_state.success_time = time.time()

        st.session_state.messages = []

if st.session_state.success_time:
    if time.time() - st.session_state.success_time < 3:
        st.success("Documento indexado com sucesso!")

if st.session_state.vector_store is not None:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Faça uma pergunta sobre o documento...")

    if question:
        with st.chat_message("user"):
            st.markdown(question)

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.spinner("Pensando..."):
            documents = search(st.session_state.vector_store, question)
            response = answer(question, documents)

        with st.chat_message("assistant"):
            st.markdown(response)

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

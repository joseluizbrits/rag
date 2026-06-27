import streamlit as st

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
    st.success(f"Arquivo recebido: {uploaded_file.name}")

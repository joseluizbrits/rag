import os
import tempfile

from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS

from streamlit.runtime.uploaded_file_manager import UploadedFile
from src.vector_store import build_vector_store


def load_pdf(path: str) -> PyPDFLoader:
    loader = PyPDFLoader(path)

    return loader.load()


def split_documents(documents: list[Document]) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)

    return splitter.split_documents(documents)


def process_pdf(uploaded_file: UploadedFile) -> FAISS:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        pdf_path = tmp_file.name

    documents = load_pdf(pdf_path)
    chunks = split_documents(documents)
    vector_store = build_vector_store(chunks)

    os.remove(pdf_path)

    return vector_store

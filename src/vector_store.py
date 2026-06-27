from dotenv import load_dotenv

from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

def build_vector_store(chunks: list[Document]) -> FAISS:
    vector_store = FAISS.from_documents(chunks, embeddings)

    return vector_store

def save_vector_store(vector_store: FAISS) -> None:
    vector_store.save_local("vector_store")

def load_vector_store(embeddings: GoogleGenerativeAIEmbeddings) -> FAISS:
    return FAISS.load_local(
        "vector_store",
        embeddings,
        allow_dangerous_deserialization=True
    )

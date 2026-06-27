from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS

from src.vector_store import embeddings, load_vector_store


def search(vector_store: FAISS, question: str) -> list[Document]:
    retriever = vector_store.as_retriever(
        search_kwargs={
            "k": 3
        }
    )

    return retriever.invoke(question)

from src.vector_store import embeddings, load_vector_store


def search(question):
    vector_store = load_vector_store(embeddings)
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})
    documents = retriever.invoke(question)

    return documents

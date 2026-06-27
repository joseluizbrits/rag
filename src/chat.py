from typing import Any

from langchain_core.documents import Document
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from src.prompts import SYSTEM_PROMPT


llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=1)

def answer(
        question: str,
        documents: list[Document]
    ) -> str | list[str | dict[Any, Any]]:
    context = "\n\n".join(doc.page_content for doc in documents)

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", f"Contexto:\n{context}\n\nPergunta:\n{question}")
    ])

    formatted_prompt = prompt.invoke({
        "context": context,
        "question": question
    })

    response = llm.invoke(formatted_prompt)

    return response.content

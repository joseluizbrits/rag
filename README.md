# 🤖 AI Knowledge Assistant

Um assistente inteligente baseado em **RAG (Retrieval-Augmented Generation)** capaz de responder perguntas sobre documentos PDF utilizando **LangChain**, **Google Gemini** e **FAISS**.

O projeto realiza a indexação semântica do conteúdo dos documentos e utiliza busca vetorial para fornecer ao modelo de linguagem apenas as informações relevantes antes de gerar uma resposta.

---

## 1. Demonstração

### 1.1. Fluxo da aplicação

```text
                PDF
                 │
                 ▼
            PyPDFLoader
                 │
                 ▼
    RecursiveCharacterTextSplitter
                 │
                 ▼
    GoogleGenerativeAIEmbeddings
                 │
                 ▼
               FAISS
                 │
                 ▼
             Retriever
                 │
                 ▼
       ChatGoogleGenerativeAI
                 │
                 ▼
             Resposta
```

---

## 2. Tecnologias

- Python
- Streamlit
- LangChain
- Google Gemini API
- FAISS
- PyPDF
- python-dotenv

---

## 3. Conceitos aplicados

Este projeto utiliza diversos conceitos modernos de Inteligência Artificial Generativa:

- Retrieval-Augmented Generation (RAG)
- Embeddings
- Busca Vetorial
- Similaridade Semântica
- Chunking
- Prompt Engineering
- Retrieval
- Large Language Models (LLMs)

---

## 4. Estrutura do projeto

```
ai-knowledge-assistant/

│── app.py

│── src/
│   ├── ingest.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── chat.py
│   └── prompts.py

│── documents/

│── .env
│── requirements.txt
```

---

## 5. Como funciona

### 5.1. Upload do PDF

O usuário envia um documento através da interface desenvolvida em Streamlit.

---

### 5.2. Ingestão

O documento é carregado utilizando:

```python
PyPDFLoader
```

---

### 5.3. Chunking

O texto é dividido utilizando:

```python
RecursiveCharacterTextSplitter
```

Isso reduz o contexto enviado ao modelo e melhora a qualidade das respostas.

---

### 5.4. Embeddings

Cada chunk é convertido em um vetor utilizando:

```python
GoogleGenerativeAIEmbeddings
```

---

### 5.5. Indexação

Os embeddings são armazenados em um índice vetorial utilizando:

```python
FAISS
```

---

### 5.6. Retrieval

Quando o usuário faz uma pergunta, o sistema recupera os **k chunks** semanticamente mais relevantes.

---

### 5.7. Geração

Os trechos recuperados são enviados juntamente com a pergunta para o **Google Gemini**, que produz a resposta final.

---

## 6. Instalação

Clone o repositório

```bash
git clone https://github.com/joseluizbrits/rag.git
```

Entre na pasta

```bash
cd ai-knowledge-assistant
```

Crie um ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente

### 6.1. Windows

```bash
.venv\Scripts\activate
```

### 6.2. Linux / macOS

```bash
source .venv/bin/activate
```

Instale as dependências

```bash
pip install -r requirements.txt
```

---

## 7. Configuração

Crie um arquivo `.env`

```env
GEMINI_API_KEY=SUA_API_KEY
```

---

## 8. Executando

```bash
streamlit run app.py
```

---

## 9. Interface

A aplicação permite:

- Upload de documentos PDF
- Indexação automática
- Chat em linguagem natural
- Histórico da conversa
- Busca semântica baseada em contexto

---

## 10. Objetivos do projeto

Este projeto foi desenvolvido para estudar e demonstrar conhecimentos em:

- Engenharia de Software
- IA Generativa
- Sistemas RAG
- LangChain
- Busca Vetorial
- Integração com LLMs
- Arquitetura de aplicações de IA

---

## 11. Referências

- LangChain
- Google Gemini API
- FAISS
- Streamlit

---

## 12. Autor

**José Luiz Brits**

- LinkedIn: linkedin.com/in/joseluizbrits
- GitHub: github.com/joseluizbrits
- Website: brits.com.br
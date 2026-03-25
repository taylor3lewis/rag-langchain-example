# 🧠 RAG LangChain Example

A simple and practical **Retrieval-Augmented Generation (RAG)** project built with **LangChain**, **ChromaDB**, and **OpenAI**.

As an example of data, the short story "A Cartomante" (The Fortune Teller) by the Brazilian writer Machado de Assis was used.

This project demonstrates how to:
- Ingest documents (PDFs)
- Generate embeddings
- Store them in a vector database
- Query the knowledge base using natural language
- Generate contextual answers using an LLM

---

## 🚀 Features

- 📚 PDF ingestion and processing
- ✂️ Smart text chunking
- 🧮 Vector embeddings with OpenAI
- 🗂️ Persistent vector database using Chroma
- 🔎 Semantic similarity search
- 🤖 Context-aware answers using GPT models
- ❌ Fallback when no relevant information is found

---

## 🧱 Project Structure
```
.
├── base_text/ # Source documents (PDFs)
├── config.py # Project configuration
├── gen_vector_base.py # Creates vector database
├── main.py # Query interface (CLI)
├── requirements.txt
├── .env_example
└── notes.txt
```


---

## ⚙️ Setup

### Clone the repository

```bash
git clone https://github.com/your-username/rag-langchain-example.git

cd rag-langchain-example

python -m venv venv

source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows

pip install -r requirements.txt
```

Configure environment variables

Create a .env file based on .env_example:

```commandline
OPENAI_API_KEY=your_api_key_here
```

## 📥 Step 1: Generate the Vector Database

Place your PDF files inside:

```
./base_text/
```

Then run:

```
python gen_vector_base.py
```

This will:

1. Load PDFs
2. Split text into chunks
3. Generate embeddings
4. Store everything in ChromaDB

## 💬 Step 2: Ask Questions

Run:

```
python main.py
```

### Then type your question:<br>
**Example:** O que a personagem Rita fez? (What did the character Rita do?)

### The response will be generated
**Answer:** Rita se envolveu em uma relação extraconjugal com Camilo, amigo de infância do marido Vilela [ Etc ... ] ( Rita became involved in an extramarital affair with Camilo, a childhood friend of her husband Vilela [ Etc... ] )

### 🧠 How It Works

- Documents are loaded from PDFs
- Text is split into chunks
- Embeddings are generated
- Stored in Chroma vector DB
- User asks a question
- System retrieves top-k relevant chunks
- LLM generates an answer based on retrieved context

### ⚠️ Limitations

- Works only with PDF input
- No UI (CLI only)
- Uses a simple similarity threshold
- No streaming or advanced retrieval strategies

### 📌 Example Prompt Logic

If relevant information is found:<br>
The model answers based strictly on retrieved context.

If not:<br>
"Não sei." (I don't know)

### 🛠️ Tech Stack
- LangChain
- ChromaDB
- OpenAI
- Python 3.10+

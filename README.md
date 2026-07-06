# Enterprise Knowledge Assistant

A Retrieval-Augmented Generation (RAG) application built using:

- LangChain
- ChromaDB
- HuggingFace Embeddings
- Ollama (Llama 3)
- Streamlit

## Features

- PDF document ingestion
- Document chunking
- Vector embeddings
- Semantic search
- AI-powered question answering

## Architecture

PDFs
↓
Chunking
↓
Embeddings
↓
ChromaDB
↓
Retriever
↓
Llama 3
↓
Answer

## Setup

1. Install dependencies

pip install -r requirements.txt

2. Install Ollama

3. Pull model

ollama pull llama3

4. Create Vector DB

python src/ingest.py

5. Run Application

streamlit run src/app.py
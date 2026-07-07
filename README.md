# Enterprise Knowledge Assistant

A Retrieval-Augmented Generation (RAG) application that enables users to upload enterprise documents and ask questions using AI-powered semantic search.

## Features

- PDF Upload through Streamlit UI
- Automatic Document Ingestion
- Document Chunking
- Vector Embeddings using HuggingFace
- ChromaDB Vector Store
- Semantic Search
- AI-Powered Question Answering using Google Gemini
- Source Citations
- Docker Support
- Interactive Chat Interface
- Knowledge Base Rebuild from UI

---

## Tech Stack

- Python
- Streamlit
- LangChain
- ChromaDB
- HuggingFace Embeddings
- Google Gemini
- PyPDF
- Docker

---

## Architecture

PDF Documents
        │
        ▼
PDF Loader
        │
        ▼
Text Chunking
        │
        ▼
HuggingFace Embeddings
        │
        ▼
ChromaDB Vector Store
        │
        ▼
Retriever
        │
        ▼
Google Gemini
        │
        ▼
Answer + Source Citations

---

## Project Structure

Enterprise-Knowledge-Assistant/

├── Runbooks/

│   ├── Azure_Operations_Guide.pdf

│   ├── Kubernetes_Runbook.pdf

│   └── Terraform_Guide.pdf

│

├── chroma_db/

│

├── src/

│   ├── app.py

│   ├── ingest.py

│   ├── rag_pipeline.py

│

├── screenshots/

│

├── requirements.txt

├── Dockerfile

├── .dockerignore

├── .gitignore

├── .env

└── README.md

---

## Installation

### Clone Repository

```bash
git clone https://github.com/Aathy016/Enterprise-Knowledge-Assistant.git

cd Enterprise-Knowledge-Assistant
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
import os
from dotenv import load_dotenv


# Load environment variables
load_dotenv()

pdf_path = "Runbooks"


# Load PDF documents
loader = PyPDFDirectoryLoader(pdf_path)
documents = loader.load()

print(f"Documents Loaded: {len(documents)}")


# Split documents into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = splitter.split_documents(documents)

print(f"Chunks Created: {len(chunks)}")


# Gemini Embeddings (Cloud based - lightweight)
embedding = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)


# Create Chroma Vector Database
db = Chroma.from_documents(
    documents=chunks,
    embedding=embedding,
    persist_directory="chroma_db"
)


print("Vector DB Created Successfully")
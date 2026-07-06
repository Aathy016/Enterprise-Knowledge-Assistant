from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma(
    persist_directory="chroma_db",
    embedding_function=embedding
)

query = "How do I restart Kubernetes deployment?"

docs = db.similarity_search(query, k=2)

for doc in docs:
    print("\n")
    print("=" * 50)
    print(doc.page_content)
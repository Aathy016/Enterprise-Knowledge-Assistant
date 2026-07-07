from langchain_community.llms import Ollama
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma(
    persist_directory="chroma_db",
    embedding_function=embedding
)

retriever = db.as_retriever()

llm = Ollama(model="llama3")

question = "How do I restart a deployment?"

docs = retriever.invoke(question)

context = "\n".join(
    [doc.page_content for doc in docs]
)

prompt = f"""
Answer only from the provided context.

Context:
{context}

Question:
{question}
"""

response = llm.invoke(prompt)

print("\nANSWER\n")
print(response)
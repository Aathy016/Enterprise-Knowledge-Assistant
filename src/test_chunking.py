from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

# Path containing PDFs
pdf_path = r"C:\Users\aathy\OneDrive\Desktop\AI Projects\Enterprise Knowledge Assistant\Runbooks"

# Load PDFs
loader = PyPDFDirectoryLoader(pdf_path)
documents = loader.load()

print(f"\nDocuments Loaded: {len(documents)}")

# Configure chunking
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100,
    separators=["\n\n", "\n", " ", ""]
)

# Split documents into chunks
chunks = splitter.split_documents(documents)

print(f"\nTotal Chunks Created: {len(chunks)}")

# Display chunks
for i, chunk in enumerate(chunks, start=1):
    print("\n" + "=" * 60)
    print(f"CHUNK {i}")
    print("=" * 60)

    print("\nSOURCE:")
    print(chunk.metadata.get("source", "Unknown"))

    print("\nCONTENT:")
    print(chunk.page_content)

    print("\n" + "-" * 60)
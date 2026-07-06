from langchain_community.document_loaders import PyPDFDirectoryLoader

# Folder containing PDF documents
pdf_path = r"C:\Users\aathy\OneDrive\Desktop\AI Projects\Enterprise Knowledge Assistant\Runbooks"

# Load all PDFs from the folder
loader = PyPDFDirectoryLoader(pdf_path)

documents = loader.load()

print(f"\nDocuments Loaded: {len(documents)}\n")

for i, doc in enumerate(documents, start=1):
    print("=" * 60)
    print(f"Document {i}")

    print("Source:", doc.metadata.get("source", "Unknown"))

    print("-" * 60)

    # Display first 500 characters
    print(doc.page_content[:500])

    print("\n")
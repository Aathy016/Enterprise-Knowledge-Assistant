
import streamlit as st
import os
import subprocess
import sys
from rag_pipeline import ask_question

st.set_page_config(
    page_title="Enterprise Knowledge Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Enterprise Knowledge Assistant")

uploaded_files = st.file_uploader(
    "📄 Upload PDF Documents",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:

    os.makedirs("Runbooks", exist_ok=True)

    for uploaded_file in uploaded_files:

        file_path = os.path.join(
            "Runbooks",
            uploaded_file.name
        )

        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

    st.success("PDF uploaded successfully.")

if st.button("🔄 Rebuild Knowledge Base"):

    with st.spinner(
        "Creating embeddings and updating vector database..."
    ):

        result = subprocess.run(
            [sys.executable, "src/ingest.py"],
            capture_output=True,
            text=True
        )

    if result.returncode == 0:

        st.success(
            "Knowledge Base Updated Successfully"
        )

        if result.stdout:
            st.code(result.stdout)

    else:

        st.error("Knowledge Base Update Failed")

        if result.stderr:
            st.code(result.stderr)

st.subheader("📚 Available Documents")

if os.path.exists("Runbooks"):

    files = os.listdir("Runbooks")

    if files:

        for file in files:
            st.write(f"📄 {file}")

    else:
        st.info("No documents found.")

if st.button("🗑️ Clear Chat"):

    st.session_state.messages = []

    st.rerun()

if "messages" not in st.session_state:

    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

prompt = st.chat_input(
    "Ask a question about your documents..."
)

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):

        st.markdown(prompt)

    try:

        answer, sources = ask_question(prompt)

        source_text = ""

        if sources:

            source_text = "\n".join(
                [f"- {source}" for source in sources]
            )

        final_response = f"""
{answer}

### 📚 Sources

{source_text}
"""

    except Exception as e:

        final_response = f"""
Error while processing request:

{str(e)}
"""

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": final_response
        }
    )

    with st.chat_message("assistant"):

        st.markdown(final_response)
import streamlit as st
from rag_pipeline import ask_question

st.title("Enterprise Knowledge Assistant")

question = st.text_input("Ask a question")

if st.button("Submit"):

    answer, sources = ask_question(question)

    st.subheader("Answer")
    st.write(answer)

    st.subheader("Sources")

    for source in sources:
        st.write(source)
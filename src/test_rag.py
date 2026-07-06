from rag_pipeline import ask_question

question = "How do I restart a kubernetes deployment?"

answer = ask_question(question)

print("\nANSWER:\n")
print(answer)
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.2",
    temperature=0.7
)

result = llm.invoke("Tell about yourself")

print(result.content)
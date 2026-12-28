
from langchain_ollama import ChatOllama

model = ChatOllama(
    model="llama3.2",
    temperature=0.7
)

result = model.invoke("Tell about yourself")

print(result.content)

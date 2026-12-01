from langchain_openai import ChatOpenAI

model = ChatOpenAI(model="gpt-5.4-mini")
cevap = model.invoke("Bana sadece 'merhaba' de.")
print(cevap.content)
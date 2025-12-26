from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate([
    ("system", "You are a helpful AI assistant. Use the context to answer."),
    ("human", "Context:\n{context}\n\nQuestion:\n{question}")
])
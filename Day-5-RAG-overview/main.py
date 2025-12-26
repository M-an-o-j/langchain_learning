from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores.faiss import FAISS
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv

load_dotenv()

docs = [
    "AI stands for Artificial Intelligence.",
    "Machine Learning is a subset of AI.",
    "LangChain is a Python library to build LLM apps.",
    "FAISS is a vector database for similarity search."
]

embeddings = OpenAIEmbeddings()

vectorstore = FAISS.from_texts(docs, embeddings)

vectorstore.save_local("faiss_index")


llm = ChatOpenAI(temperature=0.3)

def ask_rag(query, k=1):
    relevant_docs = vectorstore.similarity_search(query, k=k)
    context = "/n".join([doc.page_content for doc in relevant_docs])

    prompt = f"Answer the question based on the context below:\n\nContext:\n{context}\n\nQuestion: {query}\nAnswer:"

    return llm.invoke(prompt)

query = "What is LangChain?"
print(ask_rag(query).content)



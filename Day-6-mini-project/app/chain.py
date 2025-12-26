from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableLambda
from langchain_core.runnables.history import RunnableWithMessageHistory

from app.prompts import prompt
from app.rag import get_retriever
from app.memory import get_session_history

from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(temperature=0)
retriever = get_retriever()

# 🔑 Extract question string
extract_question = RunnableLambda(lambda x: x["question"])

# ✅ Correct RAG chain
rag_chain = (
    {
        "context": extract_question | retriever,
        "question": extract_question
    }
    | prompt
    | llm
)

# ✅ Memory wrapper (NON-deprecated)
chain_with_memory = RunnableWithMessageHistory(
    rag_chain,
    get_session_history,
    input_messages_key="question",
    history_messages_key="messages",
)

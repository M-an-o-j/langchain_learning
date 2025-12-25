from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    temperature=0.3
)

prompt = PromptTemplate(
    input_variables=["topic"],
    template="Explani {topic} in simple terms"
)

chain = prompt | llm

response = chain.invoke({"topic": "Langchain"})
print(response.content)
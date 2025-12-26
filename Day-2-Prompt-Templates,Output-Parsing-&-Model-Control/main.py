import os
from dotenv import load_dotenv
import json

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()


OPENROUTER_API_KEY = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(
    model="openai/gpt-3.5-turbo",
    openai_api_key=OPENROUTER_API_KEY,
    openai_api_base="https://openrouter.ai/api/v1",
    temperature=0.3
)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are a senior FastAPI backend engineer.
            Answer clearly and practically.
            Always return valid JSON only. 
            """
        ),
        (
            "user",
            """
            Question: {question}

            Respond strictily in this JSON format:
            {{
                "answer":"",
                "key_points": [],
                "difficulty_level":""
            }}
            """
        )
    ]
)

output_parser = StrOutputParser()

chain = prompt | llm | output_parser

response = chain.invoke(
    {
        "question": "What is FastAPI and why is is fast?"
    }
)

data = json.loads(response)

print(data["answer"])
print(data["key_points"])
print(data["difficulty_level"])

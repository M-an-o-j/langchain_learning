from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from tools_function import get_server_time
from dotenv import load_dotenv

load_dotenv()

# Initialize LLM
llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    temperature=0
)

# Register your tools
tools = [get_server_time]

# Create agent
agent = create_agent(
    tools=tools,
    model=llm,
    system_prompt="You're a robot who provides the current server time."
)

# Invoke agent with correct input key
response = agent.invoke({"input": "What is the server time?"})

final_answer = response['messages'][-1].content
print(final_answer)


from langchain_core.messages import HumanMessage
from langchain_ollama import ChatOllama
from langgraph.checkpoint.memory import MemorySaver
from langchain.agents import create_agent
from langchain_community.agent_toolkits.load_tools import load_tools
from langchain_openai import ChatOpenAI

# 实例化模型，该模型必须支持 function call
model =  ChatOpenAI(base_url='https://dashscope.aliyuncs.com/compatible-mode/v1',
                   model='qwen3.7-plus',  # 模型名称
                   openai_api_key='sk-7d13effc1df142b9a3d30eaaf18a45a9',
                   max_tokens=2000,
                   temperature=0,
                   )

# Create the agent
memory = MemorySaver()
tools = load_tools(['wikipedia', 'llm-math'], llm=model)
print( tools)
agent_executor = create_agent(model, tools, checkpointer=memory)

# Use the agent
config = {"configurable": {"thread_id": "abc123"}}

for chunk in agent_executor.stream(
        {"messages": [HumanMessage(content="计算一下300的25%是多少？")]},
                config
):
    print(chunk)
    print("----")
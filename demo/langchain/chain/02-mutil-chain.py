"""
    目的：多链组合
"""
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaLLM
from langchain_openai import ChatOpenAI

# 创建第一条链
template = "我的邻居姓{lastname}，他生了个儿子，给他儿子起个名字"

first_prompt = PromptTemplate(
    input_variables=["lastname"],
    template=template, )

# 实例化模型
# llm = OllamaLLM(model="qwen2:0.5b")
llm = ChatOpenAI(base_url='https://dashscope.aliyuncs.com/compatible-mode/v1',
                   model='qwen3.7-plus',  # 模型名称
                   openai_api_key='sk-7d13effc1df142b9a3d30eaaf18a45a9',
                   max_tokens=5000,
                   temperature=0,
                   )
first_chain = first_prompt | llm
# 创建第二条链
second_prompt = PromptTemplate(
    input_variables=["child_name"],
    template="邻居的儿子名字叫{child_name}，给他起一个小名")

second_chain = second_prompt | llm

# 链接两条链
overall_chain = first_chain | second_chain
print(overall_chain)

res = first_chain.invoke(input="李")
print(res)
print('*' * 80)
# 执行链，只需要传入第一个参数
catchphrase = overall_chain.invoke(input="王")
print(catchphrase)

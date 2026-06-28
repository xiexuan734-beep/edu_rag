"""
    目的：StrOutputParser的使用
"""
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

# 实例化模型
model = ChatOpenAI(base_url='https://dashscope.aliyuncs.com/compatible-mode/v1',
                   model='qwen3.7-plus',  # 模型名称
                   openai_api_key='sk-7d13effc1df142b9a3d30eaaf18a45a9',
                   max_tokens=5000,
                   temperature=0,
                   )
# 创建提示词模板
prompt = ChatPromptTemplate.from_template("解释{topic}是什么？回答控制20字以内")

chain = prompt | model
# 调用大模型
result = chain.invoke({"topic": "ai"})
print(f'原生的result:{result}')


# 创建 StrOutputParser
parser = StrOutputParser()
# 组装链
chain = prompt | model | parser
# 调用大模型
result = chain.invoke({"topic": "ai"})
# 输出结果
print(f'StrOutputParser result:{result}')
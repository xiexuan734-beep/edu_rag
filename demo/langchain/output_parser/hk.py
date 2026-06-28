from typing import Dict, Any
from langchain_core.output_parsers import BaseOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import OllamaLLM

model = ChatOpenAI(base_url='https://dashscope.aliyuncs.com/compatible-mode/v1',
                   model='qwen3.7-plus',  # 模型名称
                   openai_api_key='sk-7d13effc1df142b9a3d30eaaf18a45a9',
                   max_tokens=5000,
                   temperature=0,
                   )
model1 = OllamaLLM(model="qwen2:0.5b")

class diy_parser(BaseOutputParser):
    def parse(self, text: str):
        res = {}
        lines = text.strip().split('\n')
        for line in lines:
            if ':' in line:
                key, value = line.split(':', 1)
                res[key.strip()] = value.strip()
        return  res

    def get_format_instructions(self):
        return  """请以'键: 值'的格式返回信息，每行一个键值对。
                例如：
                名称: 爱因斯坦
                职业: 物理学家
                贡献: 相对论"""


diy_parser = diy_parser()
prompt = ChatPromptTemplate.from_template("解释{topic}是谁？\n{format_instructions}")
test = prompt| model
print(test.invoke({"topic": "牛顿",'format_instructions': diy_parser.get_format_instructions()}))
chain = prompt | model | diy_parser

print(chain.invoke({"topic": "牛顿",
              "format_instructions": diy_parser.get_format_instructions()}))





from langchain_core.output_parsers import BaseOutputParser
from typing import Dict, Any
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import OllamaLLM
from langchain_openai import ChatOpenAI



# 实例化模型
model = ChatOpenAI(base_url='https://dashscope.aliyuncs.com/compatible-mode/v1',
                   model='qwen3.7-plus',  # 模型名称
                   openai_api_key='sk-7d13effc1df142b9a3d30eaaf18a45a9',
                   max_tokens=1000,
                   temperature=0,
                   )

class CustomKeyValueParser(BaseOutputParser[Dict[str, Any]]):
    """解析形如'key: value'的文本"""
    def parse(self, text: str) -> Dict[str, Any]:
        """从文本中解析键值对"""
        result = {}
        lines = text.strip().split('\n')

        for line in lines:
            if ':' or '：' in line:
                key, value = line.split(':', 1)
                result[key.strip()] = value.strip()

        return result

    def get_format_instructions(self) -> str:
        """提供格式指导给模型"""
        return """请以'键: 值'的格式返回信息，每行一个键值对。
                例如：
                名称: 爱因斯坦
                职业: 物理学家
                贡献: 相对论"""


# 使用自定义解析器
custom_parser = CustomKeyValueParser()
custom_prompt = ChatPromptTemplate.from_template(
    "提供关于{person}的基本信息。\n{format_instructions}"
)

print(model.invoke("请提供关于屠呦呦的基本信息。"))
print(model.invoke("请提供关于雷军的基本信息。"))
# 组合组件
custom_chain = custom_prompt | model | custom_parser
# print(model.invoke("请提供关于屠呦呦的基本信息。"))

# 调用模型
result = custom_chain.invoke({
    "person": "屠呦呦",
    "format_instructions": custom_parser.get_format_instructions()
})
print(result)

"""
给邻居儿子取名字
"""
from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaLLM

# 创建模型对象
model = OllamaLLM(model="deepseek-r1:1.5b", base_url="http://127.0.0.1:11434")
# 创建模板
template =   "我的邻居姓{lastname}，他生了个儿子，给他儿子起个名字。"
# 创建提示词
prompt = PromptTemplate(template=template, input_variables=["lastname"])
# 获取完整提示词
prompt_text = prompt.format(lastname="王")
# 调用大模型
result = model.invoke(prompt_text)
print(result)
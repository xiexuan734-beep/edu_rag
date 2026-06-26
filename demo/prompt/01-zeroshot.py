# from langchain import PromptTemplate # Langchain 0.x版本使用
from langchain_core.prompts import PromptTemplate
# from langchain_community.llms import Ollama  # Langchain 0.x版本使用
from langchain_ollama import OllamaLLM

# model = Ollama(model="qwen2.5:7b") # Langchain 0.x版本使用
model = OllamaLLM(model="deepseek-r1:1.5b")
# 定义模板
template = "我的邻居姓{lastname}，他生了个儿子，给他儿子起个名字{name}"

prompt = PromptTemplate(
    input_variables=["lastname"],
    template=template)

prompt_text = prompt.format(lastname="谢", name="李国强")
print(prompt_text)
# result: 我的邻居姓王，他生了个儿子，给他儿子起个名字

result = model.invoke(prompt_text)
print(result)
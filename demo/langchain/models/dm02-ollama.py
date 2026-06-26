# Langchain 0.x版本使用
# from langchain_community.llms import Ollama
from langchain_ollama import OllamaLLM

# 实例化模型
# model = Ollama(model="qwen2.5:7b") # Langchain 0.x版本使用
model = OllamaLLM(model="qwen2:0.5b", base_url="http://127.0.0.1:11434")

# 获取问答结果
result = model.invoke("请给我讲个笑话吧")
print(result)
print(type(result))
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

# 实例化模型
model = ChatOllama(model="qwen2:0.5b")
# 定义提示词
messages = [
        SystemMessage(content="现在你是一个著名的诗人"),
        HumanMessage(content="我现在给你提几个词,然后给我写一首唐诗")]

# 获取问答结果
result = model.invoke(messages)
print(result)
print(type(result))
print("=" * 50)
print(result.content)
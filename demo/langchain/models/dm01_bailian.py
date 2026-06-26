# 调用langchain调用百炼
import os
import warnings

warnings.filterwarnings("ignore")


from langchain_openai import ChatOpenAI

model = ChatOpenAI(base_url=os.environ.get('base_url', 'https://dashscope.aliyuncs.com/compatible-mode/v1'),
                   model='qwen3.7-plus',  # 模型名称
                   openai_api_key='sk-7d13effc1df142b9a3d30eaaf18a45a9',
                   max_tokens=1000,
                   temperature=0,
                   )

result = model.invoke('给我讲个笑话')
print(type(result))
print("=" * 50)
print(result.content)
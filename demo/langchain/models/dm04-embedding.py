# from langchain_community.embeddings import OllamaEmbeddings # Langchain 0.x版本使用
from langchain_ollama import OllamaEmbeddings

# 初始化Ollama嵌入模型，使用mxbai-embed-large模型，温度设置为0
model = OllamaEmbeddings(model="haybu/mxbai-embed-large-latest", temperature=0)

# 对单个查询文本进行嵌入编码
res1 = model.embed_query('这是第一个测试文档')

print(f'result1->{res1}')
print(f'result1的长度->{len(res1)}')

print('=' * 100)
# 对多个文档进行批量嵌入编码
res2 = model.embed_documents(['这是第一个测试文档', '这是第二个测试文档'])
print(f'res2->{res2}')
print("=" * 50)
print(type(res2))
from langchain_chroma import Chroma
from langchain_community.document_loaders import TextLoader
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import  CharacterTextSplitter

# 文档加载
loader = TextLoader('data/pku.txt', encoding='utf-8')
text = loader.load()

# 文档分割
text_splitter = CharacterTextSplitter(separator="\n\n", chunk_size=200, chunk_overlap=30)
split_docs = text_splitter.split_documents(text)
print(f'split_docs-->{split_docs}')

# 向量化
embedding = OllamaEmbeddings(model="haybu/mxbai-embed-large-latest")
chromadaDB = Chroma.from_documents(documents=split_docs,
                                   embedding=embedding,
                                   persist_directory='./chroma_db')
print(f'chromadaDB-->{chromadaDB}')
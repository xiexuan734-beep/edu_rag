from langchain_core.prompts import PromptTemplate
from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="deepseek-r1:1.5b")

template = '我的邻居姓{lastname}，他生了个儿子，给他儿子起个名字。'

prompt = PromptTemplate(template=template, input_variables=['lastname'])

first_chain = prompt | llm

res = first_chain.invoke({'lastname': '王'})

print( res)



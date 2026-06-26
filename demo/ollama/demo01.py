import ollama

"""
ollama入门
"""
def  dm01():
    response = ollama.chat(model='deepseek-r1:1.5b',
                           messages=[{
                               "role": "user",
                               "content": "为什么天空是蓝色的"
                           }
                              ]
                           )
    print(response)
    return  response


if __name__ == '__main__':
    dm01()

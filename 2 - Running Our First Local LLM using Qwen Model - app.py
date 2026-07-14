from ollama import Client

def chat_with_ollama(prompt):
    client=Client()
    response=client.chat(
        model='llama3.2:1b',
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]
    )

    return response['message']['content']

if __name__=='__main__':
    prompt="Tell me a latest joke about Jiraffe"
    result=chat_with_ollama(prompt)
    print("Ollama response is",result)
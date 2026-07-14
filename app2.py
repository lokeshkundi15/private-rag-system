from ollama import Client

def chat_with_ollama(prompt):
    # క్లయింట్‌ను క్రియేట్ చేస్తున్నాం
    client = Client()
    
    response = client.chat(
        model='llama3.2:1b',
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    # కొత్త వెర్షన్లలో డాట్ (.) నోటేషన్ వాడాలి
    return response.message.content

if __name__ == '__main__':
    prompt = "Tell me a joke about a giraffe"
    result = chat_with_ollama(prompt)
    print("Ollama response is:", result)
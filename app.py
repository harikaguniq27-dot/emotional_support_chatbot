
from ollama import Client

client = Client(
    host="http://localhost:11434"
)

response = client.chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": "What is qwen"
        }
    ]
)

print(response.message.content)


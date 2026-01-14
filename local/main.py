import requests

url = "http://localhost:11434/api/chat"

data = {
    "model": "smollm2:135m",
    "stream": False,
    "messages": [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Please write 500 words about the Actor Robert De Niro."}
    ]
}

response = requests.post(url, json=data)
response.raise_for_status()

# Print the model's reply
print(response.json()["message"]["content"])


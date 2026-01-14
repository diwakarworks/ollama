import ollama

# Define the model and messages
model = "smollm2:135m"

messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Please write 500 words about the fall of Rome."}
]

# Create a chat completion using the ollama module
response = ollama.chat(
    model=model,
    messages=messages
)

# Print the model's reply
print(response["message"]["content"])

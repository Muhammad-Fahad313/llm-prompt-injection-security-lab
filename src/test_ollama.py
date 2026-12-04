import ollama

reply = ollama.chat(
    model="llama3.2:1b",
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
)
print(reply["message"]["content"])
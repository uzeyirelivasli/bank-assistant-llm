import ollama

sual = "What is Pandas?"

cavab = ollama.chat(
    model="llama3.2",
    messages=[
        {"role": "system", "content": "You are a Python teacher. Answer in exactly 1 sentence. Always mention the Python library."},
        {"role": "user", "content": sual},
    ],
    options={"temperature": 0.1 , "seed": 42},
)

print(cavab["message"]["content"])

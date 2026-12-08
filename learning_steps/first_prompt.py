import ollama

suallar = [
    "Pandas nədir? 2 cümlə ilə izah et.",
    "Pandas nədir? 2 cümlə ilə izah et. Python kitabxanasını nəzərdə tuturam.",
    "What is Pandas in Python? Explain in 2 sentences.",
]

for sual in suallar:
    cavab = ollama.chat(
        model="llama3.2",
        messages=[{"role": "user", "content": sual}],
    )
    print("SUAL:", sual)
    print("CAVAB:", cavab["message"]["content"])
    print("-" * 40)
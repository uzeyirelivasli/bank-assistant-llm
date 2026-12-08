import ollama

sikayet = "My card was blocked and nobody answered the phone."

# 1-ci hal: nümunəsiz
cavab1 = ollama.chat(
    model="llama3.2",
    messages=[
        {"role": "user", "content": "Classify this complaint: " + sikayet},
    ],
    options={"temperature": 0, "seed": 42},
)
print("NÜMUNƏSİZ:")
print(cavab1["message"]["content"])
print("-" * 40)

# 2-ci hal: nümunə ilə
cavab2 = ollama.chat(
    model="llama3.2",
    messages=[
        {"role": "system", "content": "Classify the complaint into one category: CARD, LOAN, APP, SERVICE. Answer with only the category word."},
        {"role": "user", "content": "I cannot log in to the mobile app."},
        {"role": "assistant", "content": "APP"},
        {"role": "user", "content": "The interest rate on my loan is too high."},
        {"role": "assistant", "content": "LOAN"},
        {"role": "user", "content": sikayet},
    ],
    options={"temperature": 0, "seed": 42},
)
print("NÜMUNƏ İLƏ:")
print(cavab2["message"]["content"])
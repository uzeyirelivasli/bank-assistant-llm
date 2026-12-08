import json
import ollama

sikayet = "My card was blocked and nobody answered the phone. I need help urgently!"

cavab = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "system",
            "content": (
                "You classify bank complaints. "
                "Return JSON with exactly two keys: "
                "'category' (one of CARD, LOAN, APP, SERVICE) "
                "and 'urgency' (one of low, medium, high)."
            ),
        },
        {"role": "user", "content": sikayet},
    ],
    format="json",
    options={"temperature": 0, "seed": 42},
)

metn = cavab["message"]["content"]
print("MƏTN:", metn)
print("TİP:", type(metn))

melumat = json.loads(metn)
print("LÜĞƏT:", melumat)
print("TİP:", type(melumat))

print("Kateqoriya:", melumat["category"])
print("Təcililik:", melumat["urgency"])
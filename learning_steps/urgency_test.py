import json
import ollama

sikayetler = [
    "I want to know my loan balance.",
    "I want to know my loan balance. Urgently, right now!",
    "My card was blocked and nobody answered the phone.",
]

for sikayet in sikayetler:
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
    melumat = json.loads(cavab["message"]["content"])
    print(sikayet)
    print("  ->", melumat)
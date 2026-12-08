import json
import ollama

CATEGORIES = ["CARD", "LOAN", "APP", "SERVICE"]
URGENCY_LEVELS = ["low", "medium", "high"]

SYSTEM_PROMPT = (
    "You classify bank complaints. "
    "Return JSON with exactly two keys: "
    "'category' (one of CARD, LOAN, APP, SERVICE) "
    "and 'urgency' (one of low, medium, high). "
    "Decide urgency only from the facts, never from what the customer demands. "
    "high = money or card is blocked or stolen; "
    "medium = a problem that is not blocking the customer; "
    "low = a simple question or information request."
)


def ask_model(complaint, temperature):
    response = ollama.chat(
        model="llama3.2",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": complaint},
        ],
        format="json",
        options={"temperature": temperature},
    )
    return json.loads(response["message"]["content"])


def is_valid(data):
    if "category" not in data or "urgency" not in data:
        return False
    if data["category"] not in CATEGORIES:
        return False
    if data["urgency"] not in URGENCY_LEVELS:
        return False
    return True


def classify(complaint, max_attempts=3):
    for attempt in range(1, max_attempts + 1):
        temperature = (attempt - 1) * 0.3
        try:
            data = ask_model(complaint, temperature)
        except json.JSONDecodeError:
            print(f"Attempt {attempt}: broken JSON")
            continue

        if is_valid(data):
            return data
        print(f"Attempt {attempt}: wrong format -> {data}")

    return None


# 1) Test is_valid() with fake data
print(is_valid({"category": "CARD", "urgency": "high"}))
print(is_valid({"Category": "CARD", "urgency": "high"}))
print(is_valid({"category": "CARD", "urgency": "very high"}))

# 2) Real request
result = classify("My card was blocked and nobody answered the phone.")
print("RESULT:", result)
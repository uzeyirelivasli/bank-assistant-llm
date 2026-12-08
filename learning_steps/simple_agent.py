import ollama


def calculate_monthly_payment(amount, annual_rate, years):
    monthly_rate = annual_rate / 100 / 12
    months = years * 12
    payment = amount * monthly_rate / (1 - (1 + monthly_rate) ** -months)
    return round(payment, 2)


def block_card(card_last4):
    return "Card ending " + card_last4 + " is now blocked."

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculate_monthly_payment",
            "description": "Calculate the monthly payment of a loan",
            "parameters": {
                "type": "object",
                "properties": {
                    "amount": {"type": "number", "description": "Loan amount in AZN"},
                    "annual_rate": {"type": "number", "description": "Yearly interest rate in percent"},
                    "years": {"type": "number", "description": "Loan term in years"},
                },
                "required": ["amount", "annual_rate", "years"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "block_card",
            "description": "Block a customer's bank card using the last 4 digits",
            "parameters": {
                "type": "object",
                "properties": {
                    "card_last4": {"type": "string", "description": "Last 4 digits of the card"},
                },
                "required": ["card_last4"],
            },
        },
    },
]

def run_tool(name, arguments, question):
    if name == "calculate_monthly_payment":
        try:
            amount = float(arguments["amount"])
            annual_rate = float(arguments["annual_rate"])
            years = float(arguments["years"])
        except (KeyError, ValueError):
            return "Error: invalid arguments."
        if amount <= 0 or annual_rate <= 0 or years <= 0:
            return "Error: all numbers must be positive."
        return calculate_monthly_payment(amount, annual_rate, years)

    if name == "block_card":
        card_last4 = str(arguments.get("card_last4", ""))
        if len(card_last4) != 4 or not card_last4.isdigit():
            return "Error: card_last4 must be exactly 4 digits."
        if card_last4 not in question:
            return "Error: this card number was not mentioned by the customer."
        answer = input("Model wants to block card " + card_last4 + ". Allow? (yes/no): ")
        if answer.strip().lower() != "yes":
            return "The customer did not approve. Card was NOT blocked."
        return block_card(card_last4)

    return "Error: unknown tool."
SYSTEM_PROMPT = (
    "You are a bank assistant. "
    "You CAN block cards and calculate loan payments by using the tools. "
    "Use a tool only if the customer clearly asks for it. "
    "Never invent tool arguments. "
    "After a tool result, report exactly what the result says."
)


def run_agent(question, max_steps=5):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": question},
    ]

    for step in range(1, max_steps + 1):
        response = ollama.chat(
            model="llama3.2",
            messages=messages,
            tools=TOOLS,
            options={"temperature": 0},
        )
        message = response["message"]
        messages.append(message)

        if not message.get("tool_calls"):
            return message["content"]

        for tool_call in message["tool_calls"]:
            name = tool_call["function"]["name"]
            arguments = tool_call["function"]["arguments"]
            print(f"[step {step}] tool request: {name} {arguments}")

            result = run_tool(name, arguments, question)
            print(f"[step {step}] tool result: {result}")

            if name == "block_card" and not result.startswith("Error"):
                return result    
            messages.append({"role": "tool", "content": str(result), "tool_name": name})

    return "Stopped: too many steps."


questions = [
    "What is the monthly payment for a 10000 AZN loan at 12 percent for 3 years?",
    "Please block my card ending in 4821.",
    "What is the capital of France?",
]

for question in questions:
    print("QUESTION:", question)
    print("ANSWER  :", run_agent(question))
    print("-" * 40)
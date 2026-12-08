import ollama


def calculate_monthly_payment(amount, annual_rate, years):
    monthly_rate = annual_rate / 100 / 12
    months = years * 12
    payment = amount * monthly_rate / (1 - (1 + monthly_rate) ** -months)
    return round(payment, 2)


tools = [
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
    }
]

question = "What is the monthly payment for a 10000 AZN loan at 12 percent for 3 years?"
messages = [{"role": "user", "content": question}]

response = ollama.chat(model="llama3.2", messages=messages, tools=tools)
message = response["message"]

if message.get("tool_calls"):
    messages.append(message)

    for tool_call in message["tool_calls"]:
        name = tool_call["function"]["name"]
        arguments = tool_call["function"]["arguments"]
        print("Model wants to call:", name, arguments)

        if name == "calculate_monthly_payment":
            result = calculate_monthly_payment(
                float(arguments["amount"]),
                float(arguments["annual_rate"]),
                float(arguments["years"]),
            )
        else:
            result = "Unknown tool"

        print("Tool result:", result)
        messages.append({"role": "tool", "content": str(result), "tool_name": name})

    final_response = ollama.chat(model="llama3.2", messages=messages, tools=tools)
    print("FINAL ANSWER:", final_response["message"]["content"])
else:
    print("No tool needed:", message["content"])
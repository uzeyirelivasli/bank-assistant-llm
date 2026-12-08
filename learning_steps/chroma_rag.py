import chromadb
import ollama

long_text = """
Card services. You can block your card in the mobile app under Card Settings.
If your card is lost or stolen, block it immediately and then call the support line.
A replacement card is delivered within 5 working days and costs 5 AZN.
Loan services. The interest rate for a personal loan is 12 percent per year.
The maximum loan amount is 20000 AZN and the maximum term is 5 years.
Early repayment is allowed without any penalty after the first 6 months.
Mobile app. To reset your app password, tap Forgot Password on the login screen.
Transfers between your own accounts are free and instant.
Transfers to other banks cost 0.5 percent of the amount.
Branches. Branches are open from 9 AM to 6 PM on weekdays.
Branches are closed on Saturdays and Sundays.
"""


def split_into_chunks(text, chunk_size=25, overlap=8):
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        end = start + chunk_size
        chunks.append(" ".join(words[start:end]))
        if end >= len(words):
            break
        start = end - overlap
    return chunks


def get_embedding(text):
    response = ollama.embed(model="nomic-embed-text", input=text)
    return response["embeddings"][0]


# Step 1: split the text
chunks = split_into_chunks(long_text)
print("Number of chunks:", len(chunks))
print("First chunk:", chunks[0])
print("-" * 40)

# Step 2: store chunks in ChromaDB
client = chromadb.Client()
collection = client.create_collection(name="bank_docs")

for index, chunk in enumerate(chunks):
    collection.add(
        ids=[str(index)],
        documents=[chunk],
        embeddings=[get_embedding(chunk)],
    )


# Step 3: search + answer
def answer_question(question):
    results = collection.query(
        query_embeddings=[get_embedding(question)],
        n_results=2,
    )
    found_chunks = results["documents"][0]
    context = "\n".join(found_chunks)

    system_prompt = (
        "You are a bank assistant. "
        "Answer the question using ONLY the context below. "
        "If the answer is not in the context, say: I do not have this information."
    )
    user_prompt = "Context:\n" + context + "\n\nQuestion: " + question

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        options={"temperature": 0, "seed": 42},
    )
    return response["message"]["content"], found_chunks


questions = [
    "How much does a replacement card cost?",
    "What is the maximum loan amount?",
    "Are branches open on Sunday?",
    "Do you offer car insurance?",
]

for question in questions:
    answer, found_chunks = answer_question(question)
    print("QUESTION:", question)
    print("CHUNKS  :", found_chunks)
    print("ANSWER  :", answer)
    print("-" * 40)
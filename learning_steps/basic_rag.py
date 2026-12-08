import numpy as np
import ollama


def get_embedding(text):
    response = ollama.embed(model="nomic-embed-text", input=text)
    return np.array(response["embeddings"][0])


def cosine_similarity(vector_a, vector_b):
    dot = np.dot(vector_a, vector_b)
    length_a = np.linalg.norm(vector_a)
    length_b = np.linalg.norm(vector_b)
    return dot / (length_a * length_b)


documents = [
    "You can block your card in the mobile app under Card Settings.",
    "The interest rate for a personal loan is 12 percent per year.",
    "Branches are open from 9 AM to 6 PM on weekdays.",
    "To reset your app password, tap Forgot Password on the login screen.",
    "Transfers between your own accounts are free and instant.",
]

# Step 1: calculate document embeddings once
document_vectors = []
for document in documents:
    document_vectors.append(get_embedding(document))


def find_best_document(question):
    question_vector = get_embedding(question)

    scores = []
    for index in range(len(documents)):
        score = cosine_similarity(question_vector, document_vectors[index])
        scores.append((score, documents[index]))

    scores.sort(reverse=True)
    best_score, best_document = scores[0]
    return best_document, best_score


def answer_question(question):
    best_document, best_score = find_best_document(question)

    system_prompt = (
        "You are a bank assistant. "
        "Answer the question using ONLY the context below. "
        "If the answer is not in the context, say: I do not have this information."
    )
    user_prompt = "Context: " + best_document + "\n\nQuestion: " + question

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        options={"temperature": 0, "seed": 42},
    )
    return response["message"]["content"], best_document, best_score


questions = [
    "How do I freeze my card?",
    "What is the interest rate for a loan?",
    "Do you have a branch in Paris?",
]

for question in questions:
    answer, used_document, score = answer_question(question)
    print("QUESTION:", question)
    print("FOUND   :", used_document, "| score:", round(score, 3))
    print("ANSWER  :", answer)
    print("-" * 40)
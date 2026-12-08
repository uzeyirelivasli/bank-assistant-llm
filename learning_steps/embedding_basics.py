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
]

question = "How do I freeze my card?"

question_vector = get_embedding(question)
print("Vector length:", len(question_vector))
print("First 5 numbers:", question_vector[:5])
print("-" * 40)

for document in documents:
    document_vector = get_embedding(document)
    score = cosine_similarity(question_vector, document_vector)
    print(round(score, 3), "|", document)
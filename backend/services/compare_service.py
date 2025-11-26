from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def compare_with_standard(user_text):
    standard_clause = "This agreement includes standard payment, termination, and confidentiality clauses."
    embeddings = model.encode([user_text, standard_clause])
    similarity = cosine_similarity(embeddings[0], embeddings[1])
    return {"similarity_score": round(float(similarity), 3)}

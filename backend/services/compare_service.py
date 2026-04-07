from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

def cosine_similarity(a, b):
    """
    Compute cosine similarity between two vectors.
    
    Args:
        a: First vector (numpy array)
        b: Second vector (numpy array)
        
    Returns:
        float: Cosine similarity score between -1 and 1
    """
    try:
        norm_a = np.linalg.norm(a)
        norm_b = np.linalg.norm(b)
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return float(np.dot(a, b) / (norm_a * norm_b))
    except Exception as e:
        print(f"Error computing similarity: {str(e)}")
        return 0.0

def compare_with_standard(user_text):
    """
    Compare user document against industry-standard clauses using semantic similarity.
    
    Args:
        user_text (str): User's legal document text
        
    Returns:
        dict: Contains similarity_score comparing to standard clauses
    """
    if not user_text or user_text.strip() == "":
        return {"similarity_score": 0.0}
    
    try:
        standard_clause = "This agreement includes standard payment, termination, and confidentiality clauses."
        embeddings = model.encode([user_text[:1000], standard_clause])
        similarity = cosine_similarity(embeddings[0], embeddings[1])
        return {"similarity_score": round(similarity, 3)}
    except Exception as e:
        print(f"Error comparing with standard: {str(e)}")
        return {"similarity_score": 0.0}

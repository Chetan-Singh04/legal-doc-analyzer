from groq import Groq
import os
from dotenv import load_dotenv

# Load API key and model from .env
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("GROQ_MODEL", "meta-llama/llama-guard-4-12b")  # default to working model

client = Groq(api_key=GROQ_API_KEY)

def summarize_text(text):
    """
    Summarizes a legal document in plain English using Groq API.
    """
    prompt = f"Summarize this legal document in plain English:\n\n{text[:4000]}"
    response = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model=MODEL_NAME
    )
    return response.choices[0].message.content.strip()

def detect_risks(text):
    """
    Detects potential risks or missing clauses in a contract.
    """
    prompt = f"Analyze this contract and list potential risks or missing clauses:\n\n{text[:4000]}"
    response = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model=MODEL_NAME
    )
    return response.choices[0].message.content.strip()

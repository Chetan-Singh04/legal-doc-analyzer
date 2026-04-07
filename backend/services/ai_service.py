from groq import Groq
import os
from dotenv import load_dotenv

# Load API key and model from .env
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("GROQ_MODEL", "mixtral-8x7b-32768")  # Using more reliable model

if not GROQ_API_KEY:
    raise EnvironmentError("GROQ_API_KEY environment variable is not set")

client = Groq(api_key=GROQ_API_KEY)

def summarize_text(text):
    """
    Summarizes a legal document in plain English using Groq API.
    
    Args:
        text (str): Legal document text to summarize
        
    Returns:
        str: Plain language summary of the document
    """
    if not text or text.strip() == "":
        return "No content to summarize."
    
    try:
        prompt = f"Summarize this legal document in plain English, highlighting key terms and obligations:\n\n{text[:4000]}"
        response = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model=MODEL_NAME
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error generating summary: {str(e)}"

def detect_risks(text):
    """
    Detects potential risks or missing clauses in a contract.
    
    Args:
        text (str): Contract text to analyze
        
    Returns:
        str: List of identified risks and missing clauses
    """
    if not text or text.strip() == "":
        return "No content to analyze for risks."
    
    try:
        prompt = f"Analyze this contract and list potential risks, missing clauses, and one-sided terms:\n\n{text[:4000]}"
        response = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model=MODEL_NAME
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error detecting risks: {str(e)}"

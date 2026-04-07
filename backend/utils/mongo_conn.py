from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize MongoDB connection
try:
    mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
    # Attempt to verify connection
    client.admin.command('ping')
    db = client["legal_analyzer"]
    collection = db["documents"]
except Exception as e:
    print(f"Warning: Could not connect to MongoDB: {str(e)}")
    db = None
    collection = None

def save_document(filename, text, summary, risks):
    """Save document analysis to MongoDB."""
    if collection is None:
        print("Warning: MongoDB not available. Document not saved to database.")
        return None
    
    try:
        doc = {
            "filename": filename,
            "text": text,
            "summary": summary,
            "risks": risks
        }
        result = collection.insert_one(doc)
        return result.inserted_id
    except Exception as e:
        print(f"Error saving document to MongoDB: {str(e)}")
        return None

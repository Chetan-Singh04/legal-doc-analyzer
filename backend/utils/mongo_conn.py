from pymongo import MongoClient
import os
from dotenv import load_dotenv
load_dotenv()

client = MongoClient(os.getenv("MONGO_URI", "mongodb://localhost:27017"))
db = client["legal_analyzer"]
collection = db["documents"]

def save_document(filename, text, summary, risks):
    doc = {
        "filename": filename,
        "text": text,
        "summary": summary,
        "risks": risks
    }
    return collection.insert_one(doc).inserted_id

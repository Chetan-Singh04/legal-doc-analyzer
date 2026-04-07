from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
from services.parser_service import extract_text_from_pdf
from services.ai_service import summarize_text, detect_risks
from services.compare_service import compare_with_standard
from utils.mongo_conn import save_document

load_dotenv()

# Validate required environment variables at startup
required_env_vars = ["GROQ_API_KEY"]
for var in required_env_vars:
    if not os.getenv(var):
        raise EnvironmentError(f"Missing required environment variable: {var}")

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return jsonify({"message": "Legal Document Analyzer API running!"})

@app.route('/upload', methods=['POST'])
def upload_document():
    try:
        if 'file' not in request.files:
            return jsonify({"error": "No file uploaded"}), 400

        file = request.files['file']
        
        if not file.filename.endswith('.pdf'):
            return jsonify({"error": "Only PDF files are allowed"}), 400
        
        if file.content_length == 0:
            return jsonify({"error": "File is empty"}), 400
        
        text = extract_text_from_pdf(file)
        
        if not text or text.strip() == "":
            return jsonify({"error": "Could not extract text from PDF. Please ensure the PDF contains readable text."}), 400
        
        summary = summarize_text(text)
        risks = detect_risks(text)
        comparison = compare_with_standard(text)

        doc_id = save_document(file.filename, text, summary, risks)

        return jsonify({
            "document_id": str(doc_id),
            "summary": summary,
            "risks": risks,
            "comparison": comparison
        })
    except Exception as e:
        return jsonify({"error": f"An error occurred: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True)

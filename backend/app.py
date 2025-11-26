from flask import Flask, request, jsonify
from flask_cors import CORS
from services.parser_service import extract_text_from_pdf
from services.ai_service import summarize_text, detect_risks
from services.compare_service import compare_with_standard
from utils.mongo_conn import save_document

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return jsonify({"message": "Legal Document Analyzer API running!"})

@app.route('/upload', methods=['POST'])
def upload_document():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files['file']
    text = extract_text_from_pdf(file)
    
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

if __name__ == '__main__':
    app.run(debug=True)

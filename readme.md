# Legal Document Analyzer

A web-based tool that enables small businesses to upload legal documents (PDF contracts) and receive **AI-powered summaries, risk alerts, and clause comparisons**. Built with **Flask**, **Groq API**, and **SentenceTransformers**, with a modern **dashboard-style frontend**.

---
## Features

- **PDF Upload & Analysis**: Upload contracts and legal documents directly from the browser.
- **AI Summaries**: Automatically generate plain-language summaries of legal text.
- **Risk Detection**: Identify potential risks, missing clauses, and one-sided terms.
- **Clause Comparison**: Compare key clauses against industry-standard templates using AI.
- **Dashboard Layout**: Modern, responsive interface with cards for Summary, Risks, and Clause Comparison.
- **Download Report**: Export analysis as a PDF.
- **Loading Indicators**: Spinner shows progress while AI processes the document.
- **Error Handling**: Robust error feedback for failed API calls or invalid files.

---

## Tech Stack

- **Backend**: Python, Flask
- **Frontend**: HTML, CSS, JavaScript
- **AI & NLP**: Groq API, SentenceTransformers
- **Database (optional)**: MongoDB for storing document metadata/history
- **Environment Management**: Python virtual environment (`venv`)
- **Other Libraries**: `pdfplumber` for PDF parsing, `python-dotenv` for environment variables, `jsPDF` for PDF export

---

## Installation

1. **Clone the repository**

```bash
git clone https://github.com/your-username/legal-doc-analyzer.git
cd legal-doc-analyzer
````

2. **Create and activate a virtual environment**

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Set up environment variables**

Create a `.env` file in the `backend` folder:

```env
GROQ_API_KEY=your_groq_api_key_here
```

---

## Running the Project

1. **Start the backend server**

```bash
python backend/app.py
```

2. **Open the frontend**

* Open `frontend/index.html` in a browser
* Or serve with a local HTTP server (recommended for fetch API support)

3. **Upload a PDF document**

* The dashboard will show **Summary**, **Risks**, and **Clause Comparison**
* Click **Download Report** to save a PDF copy

---

## Project Structure

```
legal-doc-analyzer/
│
├─ backend/
│   ├─ app.py                 # Flask server
│   ├─ services/
│   │   ├─ ai_service.py      # AI-related functions
│   │   └─ compare_service.py # Clause comparison
│   └─ requirements.txt
│
├─ frontend/
│   ├─ index.html             # Dashboard layout
│   ├─ style.css              # Styling for dashboard
│   ├─ script.js              # Frontend JS logic
│   └─ assets/                # Logos, icons, or placeholder images
│
└─ README.md
```

---

## Usage

1. Navigate to the dashboard in your browser.
2. Upload a PDF legal document.
3. Wait for the spinner while AI analyzes the document.
4. View results in **Summary**, **Risks**, and **Clause Comparison** cards.
5. Click **Download Report** to save analysis as PDF.

---

## Notes

* **Supported file types:** PDF only (`.pdf`)
* **API Limitations:** Make sure your **Groq API key** has access to the models you want to use.
* **Clause Comparison:** Uses embeddings from **SentenceTransformers** for vector similarity.

---

## Future Improvements

* Sidebar for document history and previous analyses.
* Support for Word (`.docx`) uploads.
* Advanced clause similarity visualizations.
* Multi-user authentication and cloud deployment.

---

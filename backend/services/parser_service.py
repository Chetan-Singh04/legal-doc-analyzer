import pdfplumber

def extract_text_from_pdf(file):
    """
    Extract text from a PDF file.
    
    Args:
        file: File-like object containing PDF data
        
    Returns:
        str: Extracted text from all PDF pages
        
    Raises:
        Exception: If PDF parsing fails
    """
    if not file:
        return ""
    
    try:
        text = ""
        with pdfplumber.open(file) as pdf:
            if len(pdf.pages) == 0:
                return ""
            
            for page in pdf.pages:
                try:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
                except Exception as e:
                    print(f"Warning: Could not extract text from page: {str(e)}")
                    continue
        
        return text
    except Exception as e:
        raise Exception(f"Error parsing PDF: {str(e)}")

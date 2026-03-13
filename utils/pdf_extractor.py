import PyPDF2

def extract_text_from_pdf(file):
    """
    Extracts text from an uploaded PDF file.
    
    Args:
        file: Uploaded file object (e.g., from Streamlit).
        
    Returns:
        str: Extracted text from all pages.
    """
    text = ""
    try:
        pdf_reader = PyPDF2.PdfReader(file)
        for page in pdf_reader.pages:
            extracted_text = page.extract_text()
            if extracted_text:
                text += extracted_text + " "
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")
        return None
        
    return text.strip()

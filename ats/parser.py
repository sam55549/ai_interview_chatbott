import pdfplumber
from docx import Document


def parse_resume(uploaded_file) -> str:
    """Extract raw text from an uploaded PDF or DOCX resume (Streamlit UploadedFile)."""
    name = uploaded_file.name.lower()
    if name.endswith(".pdf"):
        with pdfplumber.open(uploaded_file) as pdf:
            return "\n".join(page.extract_text() or "" for page in pdf.pages)
    elif name.endswith(".docx"):
        doc = Document(uploaded_file)
        return "\n".join(p.text for p in doc.paragraphs)
    else:
        raise ValueError("Unsupported file type. Please upload a .pdf or .docx resume.")

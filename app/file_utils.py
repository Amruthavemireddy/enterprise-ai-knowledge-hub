from PyPDF2 import PdfReader
from docx import Document

def read_file(file):
    if file.name.endswith(".pdf"):
        pdf = PdfReader(file)
        text = "".join(page.extract_text() for page in pdf.pages)
        return text
    elif file.name.endswith(".txt"):
        return file.read().decode("utf-8")
    elif file.name.endswith(".docx"):
        doc = Document(file)
        return " ".join([p.text for p in doc.paragraphs])
    else:
        return ""

import fitz  # PyMuPDF
from docx import Document

def extract_text_from_file(file_path: str) -> str:
    if file_path.endswith(".pdf"):
        return extract_pdf(file_path)
    elif file_path.endswith(".docx"):
        return extract_docx(file_path)
    elif file_path.endswith(".txt"):
        return extract_txt(file_path)
    else:
        raise ValueError("Unsupported file type")

def extract_pdf(path: str) -> str:
    text = ""
    doc = fitz.open(path)
    for page in doc:
        text += page.get_text()
    return text

def extract_docx(path: str) -> str:
    doc = Document(path)
    return "\n".join(p.text for p in doc.paragraphs)

def extract_txt(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

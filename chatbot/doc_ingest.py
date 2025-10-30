import pdfplumber
from docx import Document
import re

CHUNK_SIZE = 800
CHUNK_OVERLAP = 200

def clean_text(t: str) -> str:
    t = t.replace("\n", " ").strip()
    t = re.sub(r'\s+', ' ', t)
    return t

def chunk_text(text: str, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    text = clean_text(text)
    chunks = []
    i = 0
    while i < len(text):
        chunk = text[i:i+chunk_size]
        chunks.append(chunk)
        i += chunk_size - overlap
    return chunks

def parse_file(path):
    p = str(path)
    if p.lower().endswith(".pdf"):
        with pdfplumber.open(p) as pdf:
            return "\n".join(page.extract_text() or "" for page in pdf.pages)
    elif p.lower().endswith(".docx"):
        doc = Document(p)
        return "\n".join(p.text for p in doc.paragraphs)
    else:
        with open(p, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()

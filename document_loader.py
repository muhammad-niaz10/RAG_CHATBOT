from PyPDF2 import PdfReader
import io

def extract_text_from_pdf(file):
    pdf=PdfReader(io.BytesIO(file))

    text=""

    for page in pdf.pages:
        text+=page.extract_text()

    return text

def extract_text_from_txt(file):
    return file.decode("utf-8")

def chunking(text,chunk_size=150,overlap=40):
    chunks=[]
    start=0
    while start < len(text):
        end = start + chunk_size
        chunk=text[start:end]
        chunks.append(chunk)
        start+=chunk_size-overlap
    
    return chunks 
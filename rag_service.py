from .document_loader import extract_text_from_pdf,extract_text_from_txt,chunking
from .embedding_service import create_embedding
from  fastapi import HTTPException
from .vector_store import store_embeddings
def document_process(filename,content,content_type):

    if filename.endswith('.pdf'):
        text=extract_text_from_pdf(content)

    elif filename.endswith('.txt'):
        text=extract_text_from_txt(content)

    else:
        raise HTTPException(status_code=400,detail="only pdf and txt files are supported")

    chunks=chunking(text)

    e=[]

    for i,chunk in enumerate(chunks):
        vector = create_embedding(chunk)
        store_embeddings(vector,chunk)
        e.append({
            "id":i,
            "text":chunk,
            "vector":vector
        })



    return e
    

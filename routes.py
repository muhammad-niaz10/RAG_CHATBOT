from fastapi import APIRouter, UploadFile, File, HTTPException
from .schemas import QuestionRequest
from .document_loader import extract_text_from_pdf, extract_text_from_txt, chunking
from .rag_service import document_process
from .vector_store import query
from .embedding_service import create_embedding

import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY not found! Check your .env file.")
genai.configure(api_key=api_key)


model = genai.GenerativeModel("gemini-2.5-flash")

router = APIRouter()
ask_router = APIRouter()

@router.post("/upload_pdf")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.endswith(("pdf", "txt")):
        raise HTTPException(status_code=400, detail="Upload only pdf or txt file")

    content = await file.read()
    chunks = document_process(file.filename, content, file.content_type)

    return {
        "message": "Document uploaded and processed successfully",
        "total_chunks": len(chunks),
        "file": [file.filename, file.content_type],
        "embedding": chunks
    }

@ask_router.post("/ask_question")
def ask_question(data: QuestionRequest):
    question = data.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question can't be empty")

    question_vector = create_embedding(question)

    top_chunks_result = query(question_vector, top_k=3)
    top_chunks = [doc['document'] for doc in top_chunks_result['documents'][0]]  

    context = "\n".join([f"{i+1}. {chunk}" for i, chunk in enumerate(top_chunks)])


    prompt = f"""
Context:
{context}

Question:
{question}

Answer only using the context above.
"""
    response = model.generate_content(prompt)
    answer = response.text


    return {
        "question": question,
        "answer": answer,
        "source_chunks": top_chunks
    }
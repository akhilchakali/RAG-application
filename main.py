
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from pathlib import Path
from uuid import uuid4
from fastapi.middleware.cors import CORSMiddleware

from services.document_loader import load_and_split_pdf
from services.vector_store import store_documents
from services.rag_pipeline import generate_answer


app = FastAPI(
    title="Document AI - RAG Application",
    description="AI-powered document question answering system",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Document storage directory
DOCUMENT_DIR = Path("documents")

DOCUMENT_DIR.mkdir(exist_ok=True)


# Request model
class QuestionRequest(BaseModel):

    question: str


# Home API
@app.get("/")
def home():

    return {
        "message": "RAG Application is running"
    }


# PDF upload API
@app.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):

        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )

    file_path = DOCUMENT_DIR / f"{uuid4().hex}.pdf"

    try:

        # Read uploaded PDF
        content = await file.read()

        if not content:

            raise HTTPException(
                status_code=400,
                detail="Uploaded PDF is empty"
            )

        # Save PDF
        file_path.write_bytes(content)

        # Extract text and split into chunks
        chunks = load_and_split_pdf(
            str(file_path),
            file.filename
        )

        if not chunks:

            raise HTTPException(
                status_code=400,
                detail="No readable text found in PDF"
            )

        # Store chunks in ChromaDB
        total_chunks = store_documents(chunks)

        return {
            "success": True,
            "message": "Document uploaded successfully",
            "filename": file.filename,
            "total_chunks": total_chunks
        }

    except HTTPException:

        raise

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:

        await file.close()


# Question answering API
@app.post("/chat/ask")
def ask_question(request: QuestionRequest):

    if not request.question.strip():

        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:

        result = generate_answer(request.question)

        return {
            "success": True,
            "question": request.question,
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

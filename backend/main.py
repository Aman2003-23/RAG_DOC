from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
from rag_pipeline import RAGEngine, QueryRequest
from doc_loader import DocumentProcessor

# Create app
app = FastAPI()

# Allow frontend (React) to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # React dev server port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize RAG engine and document processor
rag_engine = RAGEngine()
doc_processor = DocumentProcessor()

# Upload directory
UPLOAD_DIR = "./uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    # Save uploaded file dynamically
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Process and split the document into chunks
    try:
        chunks = doc_processor.process_document(file_path)
    except Exception as e:
        return {"error": f"Failed to process document: {str(e)}"}

    # Create vectorstore in RAG engine
    try:
        rag_engine.create_vectorstore(chunks)
    except Exception as e:
        return {"error": f"Failed to create vectorstore: {str(e)}"}

    return {"message": f"File '{file.filename}' uploaded and indexed successfully!"}


@app.post("/query")
async def query_document(request: QueryRequest):
    # Ensure the vectorstore is ready
    if rag_engine.vectorstore is None:
        return {"error": "No document uploaded yet. Please upload a document first."}

    try:
        result = rag_engine.query(request.query)
    except Exception as e:
        return {"error": f"Failed to fetch answer: {str(e)}"}

    return result

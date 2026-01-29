
import schemas
print("SCHEMAS FILE PATH =", schemas.__file__)
print("SCHEMAS CONTENT =", dir(schemas))
from fastapi import FastAPI, UploadFile, File, BackgroundTasks, Request
from vector_store import VectorStore
from ingestion import ingest_document
from schemas import QueryRequest
from llm import generate_answer
from rate_limit import limiter
import shutil
import os

app = FastAPI()
app.state.limiter = limiter

vector_store = VectorStore()

UPLOAD_DIR = "docs/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/upload")
def upload_document(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...)
):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    background_tasks.add_task(
        ingest_document, file_path, vector_store
    )

    return {"message": "Document uploaded and processing started"}

@app.post("/query")
@limiter.limit("5/minute")
def query_docs(request: Request, data: QueryRequest):
    from sentence_transformers import SentenceTransformer

    model = SentenceTransformer("all-MiniLM-L6-v2")
    query_embedding = model.encode(data.question)

    chunks = vector_store.search(query_embedding, data.top_k)
    answer = generate_answer(chunks, data.question)

    return {
        "question": data.question,
        "answer": answer,
        "sources": chunks
    }
    
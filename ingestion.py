from sentence_transformers import SentenceTransformer
from PyPDF2 import PdfReader

model = SentenceTransformer("all-MiniLM-L6-v2")

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

def chunk_text(text):
    chunks = []
    start = 0
    while start < len(text):
        end = start + CHUNK_SIZE
        chunks.append(text[start:end])
        start += CHUNK_SIZE - CHUNK_OVERLAP
    return chunks

def read_pdf(file_path):
    reader = PdfReader(file_path)
    return " ".join(page.extract_text() for page in reader.pages)

def embed_chunks(chunks):
    return model.encode(chunks).tolist()

def ingest_document(file_path, vector_store):
    if file_path.endswith(".pdf"):
        text = read_pdf(file_path)
    else:
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

    chunks = chunk_text(text)
    embeddings = embed_chunks(chunks)
    vector_store.add(embeddings, chunks)
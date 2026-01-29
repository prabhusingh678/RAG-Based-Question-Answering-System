from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os

app = FastAPI()

# Absolute paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")

# Mount static folder
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

# Frontend route
@app.get("/")
def home():
    return FileResponse(os.path.join(STATIC_DIR, "index.html"))

# API schema
class QueryRequest(BaseModel):
    question: str

# API endpoint
@app.post("/ask")
def ask(data: QueryRequest):
    return {
        "answer": f"You asked: {data.question}"
    }
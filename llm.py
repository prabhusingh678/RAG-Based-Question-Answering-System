def generate_answer(question: str) -> str:
    return f"Generated answer for: {question}"

from transformers import pipeline

# Load once at startup (important for performance)
qa_pipeline = pipeline(
    "text-generation",
    model="gpt2",
    max_new_tokens=150
)

def generate_answer(context: str, question: str) -> str:
    """
    Generate an answer using retrieved context + user question
    """
    prompt = f"""
Answer the question using the context below.

Context:
{context}

Question:
{question}

Answer:
"""
    result = qa_pipeline(prompt)[0]["generated_text"]
    return result.strip()
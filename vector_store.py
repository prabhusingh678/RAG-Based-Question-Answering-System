import faiss
import numpy as np

class VectorStore:
    def __init__(self, dim=1536):
        self.index = faiss.IndexFlatL2(dim)
        self.vectors = []
        self.texts = []

    def add(self, embeddings, chunks):
        self.index.add(np.array(embeddings).astype('float32'))
        self.texts.extend(chunks)

    def search(self, query_embedding, top_k=5):
        D, I = self.index.search(np.array([query_embedding]).astype('float32'), top_k)
        results = [self.texts[i] for i in I[0]]
        return results

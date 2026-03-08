import numpy as np
from sentence_transformers import SentenceTransformer
from vectorstore.faiss_store import load_faiss_index


MODEL_NAME = "all-MiniLM-L6-v2"


class Retriever:
    def __init__(self, top_k: int = 3):
        self.top_k = top_k
        self.model = SentenceTransformer(MODEL_NAME)
        self.index, self.chunks = load_faiss_index()

    def search(self, query: str):
        """
        Given a user query, return top-k relevant chunks
        """

        # 1. Convert query to embedding
        query_vector = self.model.encode(
            [query],
            convert_to_numpy=True
        )

        # 2. Search FAISS index
        distances, indices = self.index.search(query_vector, self.top_k)

        # 3. Map FAISS indices back to chunks
        results = []
        for idx in indices[0]:
            results.append(self.chunks[idx])

        return results

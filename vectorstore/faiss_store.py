import faiss
import numpy as np
import pickle
from pathlib import Path


VECTOR_DIR = Path("vectorstore")
INDEX_FILE = VECTOR_DIR / "index.faiss"
META_FILE = VECTOR_DIR / "chunks.pkl"


def save_faiss_index(embeddings: np.ndarray, chunks: list):
    VECTOR_DIR.mkdir(exist_ok=True)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    faiss.write_index(index, str(INDEX_FILE))

    with open(META_FILE, "wb") as f:
        pickle.dump(chunks, f)


def load_faiss_index():
    index = faiss.read_index(str(INDEX_FILE))

    with open(META_FILE, "rb") as f:
        chunks = pickle.load(f)

    return index, chunks

    
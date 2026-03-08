from typing import List, Dict


CHUNK_SIZE = 400   # approx words
CHUNK_OVERLAP = 80


def chunk_text(text: str) -> List[str]:
    words = text.split()
    chunks = []

    start = 0
    while start < len(words):
        end = start + CHUNK_SIZE
        chunk_words = words[start:end]
        chunk = " ".join(chunk_words)
        chunks.append(chunk)

        start = end - CHUNK_OVERLAP  # overlap

    return chunks


def chunk_documents(documents: List[Dict]) -> List[Dict]:
    all_chunks = []

    for doc in documents:
        page_chunks = chunk_text(doc["text"])

        for i, chunk in enumerate(page_chunks):
            all_chunks.append({
                "chunk_id": f"{doc['source']}_{doc['page']}_{i}",
                "text": chunk,
                "source": doc["source"],
                "page": doc["page"]
            })

    return all_chunks

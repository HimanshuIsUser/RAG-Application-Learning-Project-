from ingest.load import load_pdfs
from ingest.chunk import chunk_documents
from ingest.embed import embed_chunks
from vectorstore.faiss_store import save_faiss_index, load_faiss_index


documents = load_pdfs()
chunks = chunk_documents(documents)
embeddings = embed_chunks(chunks)

save_faiss_index(embeddings, chunks)

index, stored_chunks = load_faiss_index()

print("FAISS index size:", index.ntotal)
print("Stored chunks:", len(stored_chunks))
print(stored_chunks[0])

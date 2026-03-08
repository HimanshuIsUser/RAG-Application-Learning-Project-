from ingest.load import load_pdfs
from ingest.chunk import chunk_documents
from ingest.embed import embed_chunks


documents = load_pdfs()
chunks = chunk_documents(documents)

embeddings = embed_chunks(chunks)

print("Number of chunks:", len(chunks))
print("Embedding shape:", embeddings.shape)
print("First vector sample:", embeddings[0][:5])

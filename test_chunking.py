from ingest.load import load_pdfs
from ingest.chunk import chunk_documents


documents = load_pdfs()
chunks = chunk_documents(documents)

print(f"Total chunks created: {len(chunks)}")
print(chunks[0])

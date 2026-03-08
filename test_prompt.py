from rag.retriever import Retriever
from rag.prompt_builder import build_prompt

retriever = Retriever(top_k=3)

query = "When pakistan get independence?"
chunks = retriever.search(query)

prompt = build_prompt(query, chunks)

print(prompt)

from rag.retriever import Retriever

retriever = Retriever(top_k=3)

query = "when pakistan get independence?"
results = retriever.search(query)

for r in results:
    print("SOURCE:", r["source"], "PAGE:", r["page"])
    print(r["text"][:300])
    print("-" * 50)


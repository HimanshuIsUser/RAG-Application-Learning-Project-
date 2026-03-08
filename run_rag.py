from rag.pipeline import RAGPipeline

rag = RAGPipeline(top_k=3)

while True:
    query = input("\nAsk a question (or type 'exit'): ")
    if query.lower() == "exit":
        break

    answer = rag.run(query)
    print("\nAnswer:\n", answer)

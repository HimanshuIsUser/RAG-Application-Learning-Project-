from rag.retriever import Retriever
from rag.prompt_builder import build_prompt
from rag.llm import generate_answer


class RAGPipeline:
    def __init__(self, top_k: int = 3):
        self.retriever = Retriever(top_k=top_k)

    def run(self, query: str) -> str:
        chunks = self.retriever.search(query)
        prompt = build_prompt(query, chunks)
        answer = generate_answer(prompt)
        return answer

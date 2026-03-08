def build_prompt(query: str, retrieved_chunks: list) -> str:
    """
    Build a controlled prompt using retrieved chunks
    """

    context = ""

    for i, chunk in enumerate(retrieved_chunks):
        context += f"""

        
            SOURCE {i + 1}:
            {chunk['text']}
            """

    prompt = f"""
        You are a helpful assistant.
        Answer the question ONLY using the sources below.
        If the answer is not present in the sources, say:
        "I don't know based on the provided documents."

        SOURCES:
        {context}

        QUESTION:
        {query}

        ANSWER:
        """

    return prompt

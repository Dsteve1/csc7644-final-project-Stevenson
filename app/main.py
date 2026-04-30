"""
Main application entry point.
"""

from app.rag_pipeline import retrieve_context
from app.llm_utils import ask_llm

def main():
    """
    Run chatbot loop.
    """
    context = retrieve_context()

    while True:
        question = input("Ask a question: ")

        prompt = f"""
        Use the following context to answer the question.

        Context:
        {context}

        Question:
        {question}
        """

        answer = ask_llm(prompt)

        print("\nAnswer:")
        print(answer)
        print("-" * 50)

if __name__ == "__main__":
    main()
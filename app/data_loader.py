"""
Loads text documents for the RAG pipeline.
"""

def load_documents(file_path):
    """
    Load text from a file.

    Args:
        file_path (str): Path to text file.

    Returns:
        str: File contents.
    """
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()
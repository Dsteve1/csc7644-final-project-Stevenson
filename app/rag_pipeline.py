"""
Simple RAG pipeline implementation.
"""

from app.data_loader import load_documents

def retrieve_context():
    """
    Retrieve document context.
    """
    return load_documents("data/sample_document.txt")
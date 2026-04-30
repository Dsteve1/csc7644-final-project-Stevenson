# CSC 7644 Final Project – RAG Chatbot

## Project Overview

This project was developed as the final project for CSC 7644: Applied LLM Development.

The application is a Retrieval-Augmented Generation (RAG) chatbot that answers user questions using custom document context. The system retrieves relevant information from a local text document and provides the context to an OpenAI language model to generate responses.

---

## Features

- Question answering over custom documents
- Retrieval-Augmented Generation (RAG)
- OpenAI-powered responses
- Modular Python project structure
- Environment variable support for API security

---

## Tech Stack and Architecture

### Technologies Used

- Python 3.11
- OpenAI API
- LangChain
- FAISS
- python-dotenv

### High-Level Architecture

1. User enters a question
2. The application retrieves document context
3. The prompt is augmented with retrieved content
4. OpenAI generates a response
5. The answer is displayed in the terminal

---

## Setup Instructions

### Prerequisites

- Python 3.11
- Anaconda or Python virtual environment
- OpenAI API key
- VS Code (recommended)

### Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### Create and Activate Environment

```bash
conda create -n csc7644 python=3.11
conda activate csc7644
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_api_key_here
```

---

## Running the Application

Run the chatbot with:

```bash
python -m app.main
```

Users can type questions directly into the terminal interface.

---

## Repository Organization

```text
app/
    main.py             # Main application entry point
    llm_utils.py        # OpenAI helper functions
    data_loader.py      # Loads source documents
    rag_pipeline.py     # Retrieval pipeline logic

data/
    sample_document.txt # Source document for retrieval

evaluation/
    evaluate.py         # Evaluation script
```

---

## Evaluation

The evaluation module provides a placeholder for future testing and evaluation metrics for retrieval and response quality.

---

## Attributions and Citations

This project references documentation and examples from:

- OpenAI API Documentation
- LangChain Documentation
- Python Official Documentation
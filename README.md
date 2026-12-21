# RAG Pipeline with LangChain & ChromaDB

## Project Overview

A Retrieval-Augmented Generation (RAG) pipeline that retrieves relevant information from documents and generates context-aware responses using a Large Language Model.

## Technologies Used

- Python
- LangChain
- LangChain Community
- ChromaDB
- Sentence Transformers
- Git and GitHub

## Project Structure

```text
RAG-Pipeline/
├── data/
├── models/
├── chroma_db/
├── notebooks/
├── screenshots/
├── tests/
├── src/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── rag_pipeline.py
├── venv/
├── app.py
├── explore_structure.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Folder and File Descriptions

| Folder/File | Purpose |
|---|---|
| data/ | Stores input documents |
| models/ | Stores local AI models |
| chroma_db/ | Stores persistent vector embeddings |
| notebooks/ | Contains experiments and analysis |
| screenshots/ | Stores internship deliverable screenshots |
| tests/ | Contains application tests |
| src/ | Contains core RAG components |
| venv/ | Python virtual environment |
| app.py | Application entry point |
| explore_structure.py | Explores the project directory |
| requirements.txt | Python dependencies |
| .env.example | Environment variable template |
| .gitignore | Excludes unnecessary files from Git |
| README.md | Project documentation |

## Installation

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Verify Installation

```python
import langchain
import chromadb

print("LangChain", langchain.__version__)
print("ChromaDB ready")
```

## Explore Project Structure

```powershell
python explore_structure.py
```

## Project Status

Week 1 – Day 1: Project initialization, environment setup, dependency installation and project structure documentation.

The RAG pipeline implementation is planned for subsequent development.

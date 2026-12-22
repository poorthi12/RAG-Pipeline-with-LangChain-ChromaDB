# RAG Pipeline with LangChain & ChromaDB

## Project Overview

A Retrieval-Augmented Generation (RAG) project designed to retrieve relevant information from documents and generate context-aware responses using a Large Language Model.

## Technologies Used

- Python 3.12.10
- LangChain
- LangChain Community
- ChromaDB
- Sentence Transformers
- Git and GitHub

## Project Structure

```text
RAG-Pipeline/
|-- data/
|-- models/
|-- chroma_db/
|-- notebooks/
|-- screenshots/
|-- tests/
|-- src/
|   |-- __init__.py
|   |-- document_loader.py
|   |-- text_splitter.py
|   |-- embeddings.py
|   |-- vector_store.py
|   |-- retriever.py
|   `-- rag_pipeline.py
|-- app.py
|-- explore_structure.py
|-- requirements.txt
|-- .env.example
|-- .gitignore
`-- README.md
```

## Folder Descriptions

| Directory | Description |
|---|---|
| data/ | Stores input documents for retrieval. |
| models/ | Stores local AI and embedding models when required. |
| chroma_db/ | Stores persistent vector database files. |
| notebooks/ | Contains experiments and analysis. |
| screenshots/ | Stores internship deliverable screenshots. |
| tests/ | Contains application test cases. |
| src/ | Contains core RAG pipeline modules. |
| .git/ | Stores Git version control information. |
| .venv/, venv/, venv_old/ | Previous local virtual environments, excluded from the project tree above. |

## Main Entry Point

`app.py` is the main application entry point. Currently, it verifies the successful installation of LangChain and ChromaDB.

`explore_structure.py` is a utility script for exploring the project directory.

## Key Python Modules

| Module | Intended Responsibility |
|---|---|
| document_loader.py | Loads documents from input sources. |
| text_splitter.py | Splits documents into smaller text chunks. |
| embeddings.py | Converts text into numerical vector embeddings. |
| vector_store.py | Manages vector storage and similarity search using ChromaDB. |
| retriever.py | Retrieves relevant document chunks based on user queries. |
| rag_pipeline.py | Coordinates the retrieval and generation workflow. |
| __init__.py | Identifies the src directory as a Python package. |

The core modules are currently empty placeholders and will be implemented during subsequent development.

## Configuration and Environment Variables

| File | Purpose |
|---|---|
| .env.example | Template for future environment variables and API configuration. |
| .gitignore | Prevents sensitive and unnecessary files from being committed. |
| requirements.txt | Lists the project dependencies. |

The `.env.example` file is currently empty. Environment variables will be configured when required.

## Installation

Create a Python 3.12 virtual environment outside the project directory:

```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe" -m venv "$env:USERPROFILE\rag_env"
```

Install dependencies:

```powershell
& "$env:USERPROFILE\rag_env\Scripts\python.exe" -m pip install -r requirements.txt
```

## Verify Installation

```powershell
& "$env:USERPROFILE\rag_env\Scripts\python.exe" app.py
```

Verified output:

```text
LangChain 1.7.1
ChromaDB ready
```

## Explore Project Structure

```powershell
& "$env:USERPROFILE\rag_env\Scripts\python.exe" explore_structure.py
```

## Project Progress

### Week 1 - Day 1: Project Setup

- Created the project directory structure.
- Configured the Python 3.12 virtual environment.
- Installed required dependencies.
- Verified LangChain and ChromaDB imports.

### Week 1 - Day 2: Codebase Exploration

- Listed all top-level project directories.
- Identified the main application entry point.
- Identified key Python modules and their responsibilities.
- Examined configuration and environment files.
- Documented the project structure in README.md.

## Current Status

Project initialization and codebase exploration are complete. The RAG pipeline implementation is planned for subsequent development.
# RAG Pipeline with LangChain & ChromaDB

## Project Overview

A Retrieval-Augmented Generation (RAG) project designed to retrieve relevant information from documents and generate context-aware responses using a Large Language Model (LLM).

The project aims to implement document loading, text preprocessing, embedding generation, vector storage, similarity search and context-aware response generation.

## Technologies Used

- Python 3.12.10
- LangChain
- LangChain Community
- ChromaDB
- Sentence Transformers
- VS Code
- Git and GitHub
- Python Virtual Environment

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
|-- project_task_day3.py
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

### Utility Scripts

- `explore_structure.py` — Explores the project directory and identifies Python modules.
- `project_task_day3.py` — Examines project imports and displays the planned RAG data flow.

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

## Explore Project Data Flow

```powershell
& "$env:USERPROFILE\rag_env\Scripts\python.exe" project_task_day3.py
```

## RAG Pipeline Data Flow

Retrieval-Augmented Generation combines information retrieval with Large Language Model generation to produce responses based on relevant external documents.

The planned pipeline consists of two major stages:

1. Document indexing and storage.
2. Query retrieval and response generation.

### Input

The planned application accepts:

- Documents such as PDF and TXT files.
- Text extracted from documents.
- Natural language queries entered by users.

### Processing and Transformation

| Processing Stage | Module | Input | Output |
|---|---|---|---|
| Document loading | document_loader.py | Documents | Extracted text |
| Text splitting | text_splitter.py | Extracted text | Text chunks |
| Embedding generation | embeddings.py | Text chunks | Numerical vectors |
| Vector storage | vector_store.py | Vectors and text chunks | Stored vector records |
| Information retrieval | retriever.py | User query | Relevant text chunks |
| Response generation | rag_pipeline.py | Query and retrieved context | Generated response |

### ASCII Data Flow Diagram

#### Stage 1: Document Indexing

```text
        +-----------------------+
        |    Input Documents    |
        |      PDF / TXT        |
        +-----------+-----------+
                    |
                    v
        +-----------------------+
        |  document_loader.py   |
        +-----------+-----------+
                    |
                    v
        +-----------------------+
        |    Extracted Text     |
        +-----------+-----------+
                    |
                    v
        +-----------------------+
        |   text_splitter.py    |
        +-----------+-----------+
                    |
                    v
        +-----------------------+
        |      Text Chunks      |
        +-----------+-----------+
                    |
                    v
        +-----------------------+
        |     embeddings.py     |
        +-----------+-----------+
                    |
                    v
        +-----------------------+
        |   Numerical Vectors   |
        +-----------+-----------+
                    |
                    v
        +-----------------------+
        |    vector_store.py    |
        +-----------+-----------+
                    |
                    v
        +-----------------------+
        |       ChromaDB        |
        |    Vector Database    |
        +-----------------------+
```

#### Stage 2: Retrieval and Generation

```text
        +-----------------------+
        |      User Query       |
        +-----------+-----------+
                    |
                    v
        +-----------------------+
        |    Query Embedding    |
        +-----------+-----------+
                    |
                    v
        +-----------------------+
        |     retriever.py      | <--- [ChromaDB]
        |     Vector Search     |
        +-----------+-----------+
                    |
                    v
        +-----------------------+
        | Relevant Text Chunks  |
        +-----------+-----------+
                    |
                    v
        +-----------------------+
        |    rag_pipeline.py    | <--- [User Query]
        +-----------+-----------+
                    |
                    v
        +-----------------------+
        | Large Language Model  |
        |     LLM Synthesis     |
        +-----------+-----------+
                    |
                    v
        +-----------------------+
        |  Context-Aware Answer |
        +-----------------------+
```

### Core RAG Concepts

#### 1. Embedding

Embedding is the process of converting text into numerical vectors that represent its semantic meaning.

Sentence Transformers will be used to generate embeddings for document chunks and user queries.

#### 2. Vector Search

Vector search identifies relevant document chunks by comparing the numerical representation of a user query with stored document embeddings.

ChromaDB will be used to store embeddings and perform similarity searches.

#### 3. LLM Synthesis

LLM synthesis combines the original user query with relevant retrieved document chunks to generate a meaningful and context-aware response.

LangChain will be used to coordinate the retrieval and generation workflow.

## Arrays and Data Structures

The planned RAG pipeline uses different data structures to represent and process information.

| Data Structure | Purpose |
|---|---|
| String | Represents document content and user queries. |
| List | Stores collections of documents and text chunks. |
| Array | Represents numerical embedding vectors. |
| 2D Array | Represents multiple document embedding vectors. |
| Dictionary | Stores document metadata such as source and page number. |

### Example: Document Text

```python
text = "Machine learning is a subset of artificial intelligence."
```

### Example: Text Chunks

```python
chunks = [
    "Machine learning is a subset",
    "of artificial intelligence."
]
```

### Example: Embedding Vectors

```python
embeddings = [
    [0.12, 0.45, 0.78, 0.32],
    [0.34, 0.67, 0.21, 0.89]
]
```

The numerical vectors above are illustrative examples, not actual embedding model outputs.

### Example: Document Metadata

```python
metadata = {
    "source": "machine_learning.pdf",
    "page": 1,
    "chunk_id": 0
}
```

## Expected Output

The completed RAG application is expected to produce:

- Relevant document chunks based on user queries.
- Context-aware natural language responses.
- Answers generated using retrieved document information.

### Example

```text
Input:
What is machine learning?

Retrieved Context:
Machine learning is a subset of artificial intelligence
that enables systems to learn from data.

Expected Output:
Machine learning is a branch of artificial intelligence
that allows computers to learn patterns from data and
make predictions or decisions.
```

This is an illustrative example of the expected application behaviour.

## Project Progress

### Week 1 - Day 1: Project Setup

**Status:** Completed

- Created the project directory structure.
- Configured the Python 3.12 virtual environment.
- Installed required dependencies.
- Resolved Python version and dependency compatibility issues.
- Verified LangChain and ChromaDB imports.
- Documented project setup and installation instructions.
- Initialized the Git repository.

### Week 1 - Day 2: Codebase Exploration

**Status:** Completed

- Listed all top-level project directories.
- Identified the main application entry point.
- Understood Python functions and modules.
- Identified key Python modules and their intended responsibilities.
- Examined configuration and environment files.
- Documented the project structure in README.md.
- Committed and pushed the updated documentation to GitHub.

### Week 1 - Day 3: Data Flow Mapping

**Status:** In Progress

- Identified planned application inputs.
- Mapped document processing and transformation stages.
- Identified expected application outputs.
- Understood arrays and data structures used in RAG.
- Documented embedding generation and vector search.
- Understood the role of LLM synthesis.
- Created ASCII data flow diagrams.
- Documented the planned RAG pipeline architecture.

### Week 1 - Day 4: Sample Data Loading

**Status:** Data loading completed; screenshot and Git submission pending confirmation.

- Prepared a 15-row AI/ML FAQ knowledge base in CSV format.
- Loaded the dataset successfully using Pandas.
- Inspected the dataset shape, column names and data types.
- Displayed the first five rows in the terminal.
- Verified that all four columns contain zero missing values.
- Resolved the Python interpreter mismatch.

### week 1 - Day 5: First Output using LangGraph
- Installed and configured LangGraph.
- Defined shared agent state using TypedDict.
- Implemented three functional nodes using StateGraph.
- Connected dataset loading, information retrieval and response preparation nodes.
- Successfully loaded 15 records from the sample AI/ML knowledge base.
- Displayed the state at each execution step.
- Retrieved an exact matching question with a similarity score of 1.0.
- Produced the first stateful workflow output.
- Saved execution results to results/week1_results.csv.
- Resolved the Python interpreter mismatch.

### Week 2 - Day 1: Exploratory Data Analysis

- Loaded and analyzed the sample dataset using Pandas.
- Generated descriptive statistics for 15 records.
- Verified that all columns contain zero missing values.
- Extracted question and answer lengths and word counts.
- Visualized text feature distributions using histograms.
- Analyzed feature correlations using a heatmap.
- Saved EDA visualizations and documented observations.
- Resolved the Python kernel and interpreter mismatch.  

### Week 2 - Day 2: Missing Data Handling

- Identified missing values and calculated missing percentages.
- Implemented median and mode imputation strategies.
- Checked columns exceeding 40% missing values.
- Verified zero missing values using an assertion.
- Saved the validated dataset to data/cleaned_dataset.csv.
- Retained all 15 records and 4 columns without modification.

### Week 2 - Day 3: Feature Engineering

- Reviewed existing dataset columns.
- Created four text-based features.
- Calculated word counts, text length and length ratio.
- Analyzed engineered feature distributions and correlations.
- Validated the dataset with zero missing values.
- Saved the engineered dataset with 15 records and 8 columns.

### Week 2 - Day 4: Feature Scaling

- Identified four numerical features for scaling.
- Excluded the ID column from scaling.
- Applied StandardScaler to the engineered features.
- Verified zero mean and unit population standard deviation.
- Compared feature distributions before and after scaling.
- Saved the fitted scaler to models/scaler.pkl.
- Saved the validated scaled dataset with 15 records and 8 columns.

### Week 2 - Day 5: End-to-End Data Pipeline

- Created a reusable preprocess() function.
- Integrated missing data handling and feature engineering.
- Applied StandardScaler to numerical features.
- Implemented training and inference preprocessing modes.
- Returned processed features and an optional target.
- Verified consistent training and inference outputs.
- Successfully executed the pipeline with zero errors.

## Current Status

- Week 1 tasks completed, including project setup, dataset loading and LangGraph stateful workflow execution.
- Week 2 tasks completed, including EDA, missing data handling, feature engineering and feature scaling.
- Implemented and validated an end-to-end preprocessing pipeline.
- Saved the fitted scaler for consistent future preprocessing.
- Further development will focus on semantic embeddings, vector storage, retrieval and LLM response generation.
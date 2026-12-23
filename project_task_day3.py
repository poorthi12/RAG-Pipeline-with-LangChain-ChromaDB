
from pathlib import Path

project_root = Path(".")

excluded_dirs = {
    "venv",
    ".venv",
    "venv_old",
    "__pycache__",
    ".git"
}

packages = [
    "numpy",
    "pandas",
    "torch",
    "sklearn",
    "transformers",
    "langchain",
    "chromadb",
    "sentence_transformers"
]

print("=== Project Dependency Explorer ===")

python_files = [
    file for file in project_root.rglob("*.py")
    if not excluded_dirs.intersection(file.parts)
    and file.name != Path(__file__).name
]

for package in packages:
    matched_files = []

    for file in python_files:
        content = file.read_text(
            encoding="utf-8",
            errors="ignore"
        )

        if (
            f"import {package}" in content
            or f"from {package}" in content
        ):
            matched_files.append(file)

    if matched_files:
        print(f"{package} used in {len(matched_files)} files")

print("\n--- RAG Data Flow ---")
print("INPUT: Documents and user queries")
print("PROCESS: Loading, chunking, embedding and retrieval")
print("OUTPUT: Context-aware generated answer")

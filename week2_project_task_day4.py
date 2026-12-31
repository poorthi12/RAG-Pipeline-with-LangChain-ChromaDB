import pandas as pd
from pathlib import Path

# Dataset path
data_path = Path(__file__).resolve().parent / "data" / "graph_dataset.csv"

print("=== LangGraph Sample Data Loading ===")

if data_path.exists():

    # Load dataset
    df = pd.read_csv(data_path)

    print("\nDataset loaded successfully!")

    # Dataset information
    print("\nShape:", df.shape)
    print("Number of rows:", df.shape[0])
    print("Number of columns:", df.shape[1])

    print("\nColumn names:")
    print(list(df.columns))

    print("\nData types:")
    print(df.dtypes)

    # Preview
    print("\nFirst 5 rows:")
    print(df.head().to_string(index=False))

    # Missing values
    print("\nMissing values:")
    print(df.isnull().sum())

    # Graph information
    nodes = set(df["source_node"]) | set(df["target_node"])

    print("\n=== Graph Information ===")
    print("Graph nodes:", sorted(nodes))
    print("Total nodes:", len(nodes))
    print("Total edges:", len(df))

    # Display graph transitions
    print("\nGraph transitions:")

    for _, row in df.iterrows():
        print(
            f"{row['source_node']} -> "
            f"{row['target_node']} "
            f"[{row['condition']}]"
        )

    # Validate dataset
    assert df.isnull().sum().sum() == 0, "Missing values found!"
    assert df["edge_id"].is_unique, "Duplicate edge IDs found!"

    print("\nDataset validation passed!")

else:
    print("File not found:", data_path)

import pandas as pd
import os

# Dataset path
data_path = "data/sample_dataset.csv"

# Check whether the dataset exists
if os.path.exists(data_path):

    # Load the dataset
    df = pd.read_csv(data_path)

    print("=== RAG Knowledge Base ===")
    print("Dataset loaded successfully!")

    # Display dataset dimensions
    print(f"\nShape: {df.shape}")
    print(f"Number of rows: {df.shape[0]}")
    print(f"Number of columns: {df.shape[1]}")

    # Display column names
    print(f"\nColumns: {list(df.columns)}")

    # Display data types
    print(f"\nData Types:\n{df.dtypes}")

    # Display first five rows
    print(f"\nFirst 5 Rows:\n{df.head().to_string(index=False)}")

    # Check missing values
    print(f"\nMissing Values:\n{df.isnull().sum()}")

else:
    print(f"File not found: {data_path}")

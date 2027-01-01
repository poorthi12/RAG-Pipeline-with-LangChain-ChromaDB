import pandas as pd
import numpy as np
import pickle

from pathlib import Path
from sklearn.preprocessing import StandardScaler

BASE_PATH = Path(__file__).resolve().parent.parent
SCALER_PATH = BASE_PATH / "models/scaler.pkl"

FEATURES = [
    "question_word_count",
    "answer_word_count",
    "answer_question_ratio",
    "question_length"
]


def preprocess(df, fit=False, scaler_path=SCALER_PATH):
    """Clean missing values and engineer text-based features.
    Fit StandardScaler during training or reuse it during inference.
    Return numerical features X and optional target y.
    """

    df = df.copy()
    scaler_path = Path(scaler_path)

    # 1. Handle missing values
    df["category"] = df["category"].replace(
        r"^\s*$", np.nan, regex=True
    )

    mode = df["category"].mode()

    df["category"] = df["category"].fillna(
        mode.iloc[0] if not mode.empty else "Unknown"
    )

    for col in ["question", "answer"]:
        df[col] = df[col].replace(
            r"^\s*$", np.nan, regex=True
        )

    df = df.dropna(
        subset=["question", "answer"]
    ).reset_index(drop=True)

    if df.empty:
        raise ValueError("No valid records available.")

    # 2. Feature engineering
    df["question_word_count"] = (
        df["question"].str.split().str.len()
    )

    df["answer_word_count"] = (
        df["answer"].str.split().str.len()
    )

    df["answer_question_ratio"] = (
        df["answer_word_count"] /
        df["question_word_count"].replace(0, np.nan)
    )

    df["question_length"] = df["question"].str.len()

    # 3. Separate features and target
    X = df[FEATURES].copy()

    # No supervised learning target is currently defined
    y = None

    # 4. Validate features
    assert X.isnull().sum().sum() == 0
    assert np.isfinite(X.to_numpy()).all()

    # 5. Feature scaling
    if fit:
        scaler = StandardScaler()

        X[FEATURES] = scaler.fit_transform(X[FEATURES])

        scaler_path.parent.mkdir(
            parents=True, exist_ok=True
        )

        with open(scaler_path, "wb") as f:
            pickle.dump(scaler, f)

    else:
        with open(scaler_path, "rb") as f:
            scaler = pickle.load(f)

        X[FEATURES] = scaler.transform(X[FEATURES])

    # 6. Final validation
    assert X.isnull().sum().sum() == 0
    assert np.isfinite(X.to_numpy()).all()

    return X, y


if __name__ == "__main__":

    print("=== End-to-End Data Pipeline ===")

    # Load dataset
    df = pd.read_csv(
        BASE_PATH / "data/cleaned_dataset.csv"
    )

    print("\nInput dataset shape:", df.shape)

    # Training preprocessing
    X, y = preprocess(df, fit=True)

    print("\nTraining preprocessing completed.")
    print("X shape:", X.shape)
    print("y shape:", y.shape if y is not None else "N/A")

    print("\nFirst 5 processed records:")
    print(X.head())

    print("\nMissing values:")
    print(X.isnull().sum())

    print("\nFeature means:")
    print(X.mean().round(6))

    print("\nFeature standard deviations:")
    print(X.std(ddof=0).round(6))

    # Inference preprocessing
    X_inference, _ = preprocess(df, fit=False)

    np.testing.assert_allclose(
        X.to_numpy(),
        X_inference.to_numpy()
    )

    print("\nInference preprocessing completed.")
    print("Training and inference outputs match.")
    print("Validation passed!")
    print("Pipeline ran successfully!")
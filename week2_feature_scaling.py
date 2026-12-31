import pandas as pd
import numpy as np
import pickle
from pathlib import Path
from sklearn.preprocessing import StandardScaler

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Project paths
base_path = Path(__file__).resolve().parent

# Load engineered dataset
df = pd.read_csv(
    base_path / "data/engineered_dataset.csv"
)

print("=== Feature Scaling ===")
print("\nOriginal dataset shape:", df.shape)

# Select meaningful numerical features
features = [
    "question_word_count",
    "answer_word_count",
    "answer_question_ratio",
    "question_length"
]

print("\nSelected features:")
print(features)

# Review feature statistics
print("\nBefore scaling:")
print(df[features].describe())

print("\nFeature variance:")
print(df[features].var())

# Apply StandardScaler
scaler = StandardScaler()

df_scaled = df.copy()

df_scaled[features] = scaler.fit_transform(
    df[features]
)

print("\nAfter scaling:")
print(df_scaled[features].describe())

# Verify scaling
print("\nMean after scaling:")
print(df_scaled[features].mean().round(6))

print("\nStandard deviation after scaling:")
print(df_scaled[features].std(ddof=0).round(6))

# Preview scaled features
print("\nFirst 5 scaled records:")
print(df_scaled[features].head())

# Validate scaled dataset
assert df_scaled.isnull().sum().sum() == 0
assert np.isfinite(
    df_scaled[features].to_numpy()
).all()

print("\nValidation passed!")

# Create output directories
(base_path / "models").mkdir(exist_ok=True)
(base_path / "docs").mkdir(exist_ok=True)

# Save fitted scaler
with open(base_path / "models/scaler.pkl", "wb") as f:
    pickle.dump(scaler, f)

# Save scaled dataset
df_scaled.to_csv(
    base_path / "data/scaled_dataset.csv",
    index=False
)

# Compare distributions before and after scaling
fig, axes = plt.subplots(
    len(features), 2, figsize=(12, 14)
)

for i, col in enumerate(features):

    axes[i, 0].hist(
        df[col],
        bins=8,
        color="skyblue",
        edgecolor="black"
    )
    axes[i, 0].set_title(f"{col} - Before")

    axes[i, 1].hist(
        df_scaled[col],
        bins=8,
        color="lightgreen",
        edgecolor="black"
    )
    axes[i, 1].set_title(f"{col} - After")

plt.suptitle("Feature Scaling Comparison")
plt.tight_layout()

plt.savefig(
    base_path / "docs/scaling_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nFinal dataset shape:", df_scaled.shape)

print("\nFiles saved successfully:")
print("models/scaler.pkl")
print("data/scaled_dataset.csv")
print("docs/scaling_comparison.png")
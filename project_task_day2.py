import pandas as pd

# Load dataset
df = pd.read_csv("data/sample_dataset.csv")

print("=== Missing Data Analysis ===")

# Identify missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

print("\nTotal missing values:", df.isnull().sum().sum())

# Missing percentage
missing_percentage = df.isnull().mean() * 100

print("\nMissing percentage:")
print(missing_percentage)

# Identify columns with more than 40% missing
high_missing = missing_percentage[missing_percentage > 40]

print("\nColumns with more than 40% missing:")
print(high_missing)

# Numeric columns: median imputation
num_cols = df.select_dtypes(include="number").columns

for col in num_cols:
    if df[col].isnull().any():
        df[col] = df[col].fillna(df[col].median())

# Categorical column: mode imputation
if df["category"].isnull().any():
    mode = df["category"].mode()
    df["category"] = df["category"].fillna(
        mode.iloc[0] if not mode.empty else "Unknown"
    )

# Remove incomplete question-answer records
df = df.dropna(subset=["question", "answer"])

# Verify missing values after cleaning
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Validation
assert df.isnull().sum().sum() == 0, "Missing values still exist!"

print("\nValidation passed: Zero missing values.")

# Save cleaned dataset
df.to_csv("data/cleaned_dataset.csv", index=False)

print("Final dataset shape:", df.shape)
print("Saved: data/cleaned_dataset.csv")
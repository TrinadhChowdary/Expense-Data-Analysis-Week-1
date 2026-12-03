
import pandas as pd
from pathlib import Path

# 1. Read the original dataset
folder = Path(__file__).parent
df = pd.read_csv(folder / "expenses.csv")

print("Original Dataset:")
print(df.head())

# 2. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# 4. Handle missing values
df["Description"] = df["Description"].fillna("Unknown")
df["Category"] = df["Category"].fillna("Unknown")
df["Account"] = df["Account"].fillna("Unknown")

# 5. Convert Date into date format
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# 6. Convert Amount into numeric format
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

# 7. Remove rows with invalid Date or Amount
df = df.dropna(subset=["Date", "Amount"])

# 8. Keep only valid transaction types
df["Type"] = df["Type"].astype(str).str.strip().str.title()
df = df[df["Type"].isin(["Expense", "Income"])]

# 9. Remove negative amounts
df = df[df["Amount"] >= 0]

# 10. Remove duplicate rows
df = df.drop_duplicates()

# 11. Save the cleaned dataset
df.to_csv(folder / "clean.csv", index=False)

print("\nData Cleaning Completed!")
print("Cleaned Dataset:")
print(df.head())

print("\nFinal Dataset Shape:", df.shape)
print("Cleaned file saved as clean.csv")

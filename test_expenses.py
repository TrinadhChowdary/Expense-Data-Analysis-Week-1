
import pandas as pd
from pathlib import Path

folder = Path(__file__).parent

# Load cleaned dataset
df = pd.read_csv(folder / "clean.csv")

print("Starting Project Tests...\n")

# Test 1: Check whether cleaned file exists
assert (folder / "clean.csv").exists()
print("Test 1 Passed: Cleaned file exists")

# Test 2: Check missing values
assert df["Description"].isnull().sum() == 0
print("Test 2 Passed: No missing descriptions")

# Test 3: Check duplicate records
assert df.duplicated().sum() == 0
print("Test 3 Passed: No duplicate rows")

# Test 4: Check negative amounts
assert (df["Amount"] >= 0).all()
print("Test 4 Passed: No negative amounts")

# Test 5: Check transaction types
assert df["Type"].isin(["Expense", "Income"]).all()
print("Test 5 Passed: Valid transaction types")

# Test 6: Check total expense
total = df[df["Type"] == "Expense"]["Amount"].sum()
assert round(total, 2) == 3392.15
print("Test 6 Passed: Total expense is correct")

# Test 7: Check cleaned dataset size
assert len(df) == 18
print("Test 7 Passed: Dataset contains 18 rows")

print("\nAll 7 tests passed successfully!")

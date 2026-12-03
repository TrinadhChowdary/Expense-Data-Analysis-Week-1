import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Read cleaned dataset
folder = Path(__file__).parent
df = pd.read_csv(folder / "clean.csv")

# 2. Select only expense transactions
expenses = df[df["Type"] == "Expense"]

# 3. Calculate category-wise expense totals
category_totals = expenses.groupby("Category")["Amount"].sum()

# 4. Display category-wise totals
print("Category-wise Expense Totals:")
print(category_totals)

# 5. Calculate total expenses
total_expenses = expenses["Amount"].sum()
print("\nTotal Expenses:", total_expenses)

# 6. Calculate average expense
average_expense = expenses["Amount"].mean()
print("Average Expense:", round(average_expense, 2))

# 7. Save category-wise totals
category_totals.to_csv(
    folder / "category_expense_totals.csv",
    header=["Total Amount"]
)

# 8. Create bar chart
plt.figure(figsize=(9, 5))

category_totals.plot(kind="bar")

plt.title("Category-wise Expense Analysis")
plt.xlabel("Expense Category")
plt.ylabel("Total Amount (INR)")
plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

# 9. Save and display chart
plt.savefig(folder / "category_expenses.png")
plt.show()

print("\nAnalysis completed successfully!")

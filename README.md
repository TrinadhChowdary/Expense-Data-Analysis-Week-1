# Expense Data Cleaning and Analysis

## 1. Project Description
This project uses Python to clean and analyze an expense dataset. It identifies missing values, removes duplicate records, and performs category-wise expense analysis.

## 2. Objectives
- Clean the original expense dataset.
- Handle missing values.
- Remove duplicate records.
- Calculate category-wise expenses.
- Calculate total and average expenses.
- Visualize expenses using a bar chart.

## 3. Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib

## 4. Project Files
- `expenses.csv` – Original dataset.
- `clean.csv` – Cleaned dataset.
- `clean_expenses.py` – Data cleaning program.
- `expense_analysis.py` – Expense analysis and visualization.
- `test_expenses.py` – Testing program.
- `category_expense_totals.csv` – Category-wise expense totals.
- `category_expenses.png` – Expense bar chart.

## 5. How to Run

Install the required libraries:

```bash
python -m pip install pandas numpy matplotlib
```

Run the cleaning program:

```bash
python clean_expenses.py
```

Run the analysis program:

```bash
python expense_analysis.py
```

Run the tests:

```bash
python test_expenses.py
```

## 6. Observations

- Four missing descriptions were identified and replaced with "Unknown".
- One duplicate record was removed.
- The cleaned dataset contains 18 records.
- Social Life has the highest expense.
- Transportation has the lowest expense.

### Category-wise Expenses

| Category | Amount (INR) |
|---|---:|
| Food | 959.15 |
| Household | 303.00 |
| Other | 400.00 |
| Social Life | 1700.00 |
| Transportation | 30.00 |

**Total Expenses:** ₹3,392.15

**Average Expense:** ₹242.30

## 7. Testing
All 7 validation tests passed successfully.

## 8. Limitations
- The analysis uses a small practice dataset.
- The results depend on the accuracy of the input data.
- The analysis covers only the available transactions.

## 9. Conclusion
This project demonstrates data cleaning, exploratory data analysis, basic statistical calculations, data visualization, and testing using Python libraries.

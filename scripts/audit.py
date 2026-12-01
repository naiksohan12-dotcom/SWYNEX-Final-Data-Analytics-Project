import pandas as pd

df = pd.read_csv("data/Student_Depression_Dataset.csv")

# 1. Missing values
print("Missing values:\n", df.isna().sum())

# 2. Duplicate rows
print("\nDuplicate rows:", df.duplicated().sum())

# 3. Data types
print("\nData types:\n", df.dtypes)

# 4. Inconsistent values
for col in df.select_dtypes(include=["object", "string"]).columns:
    print(f"\n{col}:\n", df[col].value_counts())

print("\n", df.describe().T)

# 5. Suspicious rows
print("\nSemester 0:", (df["Current_semester"] == 0).sum())
print("Semester > 12:", (df["Current_semester"] > 12).sum())
print("Zero cost:", (df["Cost_without_study"] <= 0).sum())
print("Age < 20 but married/separated:",
      ((df["Age"] < 20) & (df["Marital_status"] != "Unmarried")).sum())
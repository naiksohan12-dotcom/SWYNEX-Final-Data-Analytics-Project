import pandas as pd

df = pd.read_csv("data/Student_Depression_Dataset.csv")

# 1. Lowercase column names
df.columns = [c.strip().lower() for c in df.columns]

# 2. Remove extra spaces from text values
for col in df.select_dtypes(include=["object", "string"]).columns:
    df[col] = df[col].str.strip()

# 3. Correct labels
df["family_background"] = df["family_background"].replace({"Rich class": "Upper class"})

# 4. Convert Yes/No to 1/0 (for analysis)
df["friend_circle"] = df["friend_circle"].map({"Yes": 1, "No": 0})
df["depression"] = df["depression"].map({"Yes": 1, "No": 0})

# 5. Set correct data types for categorical columns
for col in ["gender", "family_background", "relationship_status",
            "marital_status", "living_style", "home_division"]:
    df[col] = df[col].astype("category")

df["health_condition"] = pd.Categorical(
    df["health_condition"],
    categories=["Critical", "Abnormal", "Normal", "Good"],
    ordered=True,
)

# 6. Round CGPA to 2 decimal places
df["cgpa"] = df["cgpa"].round(2)

# 7. Flag suspicious rows instead of deleting them
df["flag_semester_zero"] = (df["current_semester"] == 0).astype(int)
df["flag_semester_over_12"] = (df["current_semester"] > 12).astype(int)
df["flag_zero_cost"] = (df["cost_without_study"] <= 0).astype(int)
df["flag_minor_married"] = ((df["age"] < 20) & (df["marital_status"] != "Unmarried")).astype(int)

flags = [c for c in df.columns if c.startswith("flag_")]
df["any_flag"] = df[flags].max(axis=1)

# 8. New useful columns
df["age_group"] = pd.cut(df["age"], [16, 20, 23, 26, 30], labels=["17-20", "21-23", "24-26", "27-30"])

# 9. Save the cleaned file 
df.to_csv("data/cleaned_student_depression.csv", index=False)

print(df.shape)
print(df.dtypes)
print("Flagged rows:", df["any_flag"].sum())
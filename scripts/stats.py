import pandas as pd

df = pd.read_csv("data/cleaned_student_depression.csv")

print(df[["age", "current_semester", "cgpa", "cost_without_study"]].describe().round(2))
print("\nOverall depression rate:", round(df["depression"].mean(), 3))

for col in ["gender", "family_background", "health_condition",
            "relationship_status", "age_group", "friend_circle"]:
    print(f"\nDepression rate by {col}:")
    print(df.groupby(col, observed=True)["depression"].agg(["mean", "count"]).round(3))

print("\nCorrelation with depression:")
print(df[["age", "current_semester", "cgpa", "cost_without_study",
          "friend_circle", "depression"]].corr().round(2)["depression"])
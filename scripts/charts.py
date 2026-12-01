import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
df = pd.read_csv("data/cleaned_student_depression.csv")
overall = df["depression"].mean() * 100

def rate_chart(col, title, filename, order=None):
    rates = (df.groupby(col, observed=True)["depression"].mean() * 100)
    if order:
        rates = rates.reindex(order)
    ax = rates.plot(kind="bar", color="#2563eb", figsize=(7, 4.5), rot=0)
    ax.axhline(overall, color="red", linestyle="--", label=f"Overall {overall:.1f}%")
    for i, v in enumerate(rates.values):
        ax.text(i, v + 1, f"{v:.1f}%", ha="center")
    ax.set_ylabel("Depression rate (%)")
    ax.set_title(title)
    ax.legend()
    plt.tight_layout()
    plt.savefig(f"charts/{filename}", dpi=120)
    plt.close()

# 1. Overall split
df["depression"].map({0: "No", 1: "Yes"}).value_counts().plot(
    kind="pie", autopct="%1.1f%%", figsize=(5, 5), colors=["#93c5fd", "#2563eb"])
plt.title("Overall depression split")
plt.ylabel("")
plt.tight_layout(); plt.savefig("charts/01_overall_split.png", dpi=120); plt.close()

# 2-6. Depression rate by group
rate_chart("health_condition", "Depression rate by health condition", "02_health_condition.png",
           ["Critical", "Abnormal", "Normal", "Good"])
rate_chart("relationship_status", "Depression rate by relationship status", "03_relationship.png")
rate_chart("friend_circle", "Depression rate by friend circle (0 = No, 1 = Yes)", "04_friend_circle.png")
rate_chart("family_background", "Depression rate by family background", "05_family_background.png",
           ["Lower Middle class", "Middle class", "Upper class"])
rate_chart("age_group", "Depression rate by age group", "06_age_group.png")

# 7. Correlation heatmap
cols = ["age", "current_semester", "cgpa", "cost_without_study", "friend_circle", "depression"]
plt.figure(figsize=(7, 5.5))
sns.heatmap(df[cols].corr(), annot=True, fmt=".2f", cmap="coolwarm", center=0)
plt.title("Correlation heatmap")
plt.tight_layout(); plt.savefig("charts/07_correlation.png", dpi=120); plt.close()

# 8. CGPA distribution by depression
plt.figure(figsize=(7, 4.5))
sns.histplot(data=df, x="cgpa", hue="depression", bins=25, multiple="layer")
plt.title("CGPA distribution by depression (1 = Yes)")
plt.tight_layout(); plt.savefig("charts/08_cgpa_distribution.png", dpi=120); plt.close()
print("Charts saved in charts/")
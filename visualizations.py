import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

df = pd.read_csv("train.csv")

# ==============================================================================
# 1. BAR CHART — Average Grade by High School Type
# ==============================================================================
hs_cols = [c for c in df.columns if c.startswith("High_School_Type_")]
hs_types = [c.replace("High_School_Type_", "") for c in hs_cols]
avg_by_hs = [df.loc[df[c] == 1, "Grade"].mean() for c in hs_cols]

plt.figure(figsize=(8, 5))
bars = plt.bar(hs_types, avg_by_hs, color=["#F32121", "#4CAF50", "#FF9800"])
plt.title("Average Grade by High School Type", fontsize=14, fontweight="bold")
plt.ylabel("Average Grade")
plt.xlabel("High School Type")
for bar, val in zip(bars, avg_by_hs):
    plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.05, f"{val:.2f}", ha="center", fontweight="bold")
plt.tight_layout()
plt.savefig("chart_bar_hs_type.png", dpi=150)
plt.close()

# ==============================================================================
# 2. LINE CHART — Average Grade by Weekly Study Hours
# ==============================================================================
study_avg = df.groupby("Weekly_Study_Hours")["Grade"].mean()

plt.figure(figsize=(8, 5))
plt.plot(study_avg.index, study_avg.values, marker="o", linewidth=2, color="#9C27B0")
plt.title("Average Grade by Weekly Study Hours", fontsize=14, fontweight="bold")
plt.ylabel("Average Grade")
plt.xlabel("Weekly Study Hours")
plt.xticks(study_avg.index)
plt.tight_layout()
plt.savefig("chart_line_study_hours.png", dpi=150)
plt.close()

# ==============================================================================
# 3. PIE CHART — Grade Distribution (binned)
# ==============================================================================
bins = [0, 6, 7, 8, 9, 10]
labels = ["5.0-6.0", "6.1-7.0", "7.1-8.0", "8.1-9.0", "9.1-10"]
df["Grade_Bin"] = pd.cut(df["Grade"], bins=bins, labels=labels)
grade_counts = df["Grade_Bin"].value_counts().sort_index()

plt.figure(figsize=(7, 7))
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
        colors=["#F44336", "#FF9800", "#FFEB3B", "#4CAF50", "#2196F3"], startangle=140)
plt.title("Grade Distribution", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("chart_pie_grades.png", dpi=150)
plt.close()

# ==============================================================================
# 4. HISTOGRAM — Distribution of Exam Scores
# ==============================================================================
plt.figure(figsize=(8, 5))
plt.hist(df["Grade"], bins=20, color="#00BCD4", edgecolor="black", alpha=0.85)
plt.title("Distribution of Exam Scores", fontsize=14, fontweight="bold")
plt.ylabel("Frequency")
plt.xlabel("Grade")
plt.axvline(df["Grade"].mean(), color="red", linestyle="--", label=f'Mean = {df["Grade"].mean():.2f}')
plt.legend()
plt.tight_layout()
plt.savefig("chart_histogram_grades.png", dpi=150)
plt.close()

# ==============================================================================
# 5. BOX PLOT — Grade by Attendance Level
# ==============================================================================
att_map = {0: "Never", 1: "Sometimes", 2: "Always"}
df["Attendance_Label"] = df["Attendance"].map(att_map)

plt.figure(figsize=(8, 5))
sns.boxplot(x="Attendance_Label", y="Grade", hue="Attendance_Label", data=df, order=["Never", "Sometimes", "Always"],
            palette=["#F44336", "#FF9800", "#4CAF50"], legend=False)
plt.title("Grade Distribution by Attendance Level", fontsize=14, fontweight="bold")
plt.ylabel("Grade")
plt.xlabel("Attendance")
plt.tight_layout()
plt.savefig("chart_box_attendance.png", dpi=150)
plt.close()

# ==============================================================================
# 6. HEATMAP — Correlation Between Variables
# ==============================================================================
numeric_df = df.drop(columns=["Student_ID", "Grade_Bin", "Attendance_Label"])
corr = numeric_df.corr()

plt.figure(figsize=(12, 10))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0,
            square=True, linewidths=0.5, cbar_kws={"shrink": 0.8}, annot_kws={"size": 7})
plt.title("Correlation Heatmap", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("chart_heatmap.png", dpi=150)
plt.close()

print("Charts saved:")
print("  1. chart_bar_hs_type.png")
print("  2. chart_line_study_hours.png")
print("  3. chart_pie_grades.png")
print("  4. chart_histogram_grades.png")
print("  5. chart_box_attendance.png")
print("  6. chart_heatmap.png")

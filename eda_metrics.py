"""
Exploratory Data Analysis (EDA) -- Key Metrics
Dataset: student_prediction_cleaned.csv
Metrics: Average Attendance, Average Marks, Pass Rate, Failure Rate, Highest Score, Lowest Score
"""

import pandas as pd

# Load the cleaned dataset
df = pd.read_csv("student_prediction_cleaned.csv")

print("=" * 60)
print("       STUDENT PERFORMANCE -- KEY METRICS")
print("=" * 60)
print(f"\nTotal students in dataset: {len(df)}\n")

# 1. Average Attendance
# Attendance is already ordinal in cleaned data: 0 = Never, 1 = Sometimes, 2 = Always
attendance_labels = {0: "Never", 1: "Sometimes", 2: "Always"}
avg_attendance = df["Attendance"].mean()
attendance_mode = df["Attendance"].mode()[0]

print("1. ATTENDANCE")
print(f"   Most common attendance level : {attendance_labels[attendance_mode]}")
print(f"   Average (0=Never, 2=Always) : {avg_attendance:.2f}")

att_counts = df["Attendance"].value_counts()
for code, label in attendance_labels.items():
    count = att_counts.get(code, 0)
    pct = count / len(df) * 100
    print(f"   {label:12s} -> {count:4d} students ({pct:.1f}%)")

# 2. Average Marks (Grade)
avg_grade = df["Grade"].mean()
median_grade = df["Grade"].median()
std_grade = df["Grade"].std()

print(f"\n2. AVERAGE MARKS (Grade)")
print(f"   Mean   : {avg_grade:.2f}")
print(f"   Median : {median_grade:.2f}")
print(f"   Std Dev: {std_grade:.2f}")

# 3. Pass Rate
pass_threshold = 5.0
passed = (df["Grade"] >= pass_threshold).sum()
pass_rate = passed / len(df) * 100

print(f"\n3. PASS RATE (Grade >= {pass_threshold})")
print(f"   Students passed : {passed} / {len(df)}")
print(f"   Pass rate       : {pass_rate:.2f}%")

# 4. Failure Rate
failed = (df["Grade"] < pass_threshold).sum()
fail_rate = failed / len(df) * 100

print(f"\n4. FAILURE RATE (Grade < {pass_threshold})")
print(f"   Students failed: {failed} / {len(df)}")
print(f"   Fail rate      : {fail_rate:.2f}%")

# 5. Highest Score
highest = df["Grade"].max()
top_students = df[df["Grade"] == highest]["Student_ID"].tolist()

print(f"\n5. HIGHEST SCORE")
print(f"   Score  : {highest}")
print(f"   Students: {', '.join(top_students)} ({len(top_students)} student(s))")

# 6. Lowest Score
lowest = df["Grade"].min()
bottom_students = df[df["Grade"] == lowest]["Student_ID"].tolist()

print(f"\n6. LOWEST SCORE")
print(f"   Score  : {lowest}")
print(f"   Students: {', '.join(bottom_students)} ({len(bottom_students)} student(s))")

# Summary Table
print("\n" + "=" * 60)
print("                 SUMMARY TABLE")
print("=" * 60)
summary = pd.DataFrame({
    "Metric": [
        "Total Students",
        "Average Attendance (0-2 scale)",
        "Most Common Attendance",
        "Average Grade",
        "Median Grade",
        "Pass Rate",
        "Failure Rate",
        "Highest Score",
        "Lowest Score",
    ],
    "Value": [
        len(df),
        f"{avg_attendance:.2f}",
        attendance_labels[attendance_mode],
        f"{avg_grade:.2f}",
        f"{median_grade:.2f}",
        f"{pass_rate:.2f}%",
        f"{fail_rate:.2f}%",
        highest,
        lowest,
    ],
})
print(summary.to_string(index=False))

# Grade Distribution
print("\n" + "=" * 60)
print("           GRADE DISTRIBUTION")
print("=" * 60)
grade_dist = df["Grade"].value_counts().sort_index()
for grade, count in grade_dist.items():
    bar = "#" * (count // 3)
    print(f"   {grade:5.1f} | {bar} ({count})")

print("\n" + "=" * 60)
print("                 EDA COMPLETE")
print("=" * 60)

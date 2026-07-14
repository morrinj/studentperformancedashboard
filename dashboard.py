import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Student Performance Dashboard", layout="wide")

st.markdown("""
<style>
    /* Mobile-friendly KPI metrics */
    [data-testid="stMetric"] {
        background-color: #f0f2f6;
        border-radius: 10px;
        padding: 12px 16px;
    }
    /* Responsive table font */
    [data-testid="stDataFrame"] { font-size: 0.85rem; }
    /* Tighter vertical spacing on mobile */
    @media (max-width: 768px) {
        .block-container { padding-top: 1.5rem; padding-bottom: 1rem; }
        [data-testid="stMetric"] { padding: 8px 10px; }
        h1 { font-size: 1.4rem !important; }
        h2 { font-size: 1.15rem !important; }
        h3 { font-size: 1rem !important; }
    }
</style>
""", unsafe_allow_html=True)

df = pd.read_csv("train.csv")

att_map = {0: "Never", 1: "Sometimes", 2: "Always"}
df["Attendance_Label"] = df["Attendance"].map(att_map)

hs_cols = [c for c in df.columns if c.startswith("High_School_Type_")]
hs_map = {c: c.replace("High_School_Type_", "") for c in hs_cols}
for col, label in hs_map.items():
    df.loc[df[col] == 1, "HS_Type"] = label

pass_threshold = 5.0
df["Passed"] = df["Grade"] >= pass_threshold

# KPIs
total = len(df)
hs_count = df["HS_Type"].nunique()
avg_grade = df["Grade"].mean()
pass_rate = df["Passed"].mean() * 100
fail_rate = 100 - pass_rate
avg_attendance = df["Attendance"].mean()
low_att = (df["Attendance"] < 2).sum()
top_10 = df.nlargest(int(total * 0.1), "Grade")
bottom_10 = df.nsmallest(int(total * 0.1), "Grade")

# ==============================================================================
# HEADER
# ==============================================================================
st.title("Student Performance Dashboard")
st.caption(f"Descriptive & Diagnostic Analytics | {total} Students | Training Set")

# ==============================================================================
# KPI ROW (2 rows of 3 for better mobile/tablet rendering)
# ==============================================================================
kpi_row1 = st.columns(3)
kpi_row1[0].metric("Total Students", total)
kpi_row1[1].metric("School Types", hs_count)
kpi_row1[2].metric("Average Grade", f"{avg_grade:.2f}")

kpi_row2 = st.columns(3)
kpi_row2[0].metric("Pass Rate", f"{pass_rate:.1f}%")
kpi_row2[1].metric("Failure Rate", f"{fail_rate:.1f}%")
kpi_row2[2].metric("Avg Attendance", f"{avg_attendance:.2f}")

st.divider()

# ==============================================================================
# ATTENDANCE ANALYSIS
# ==============================================================================
st.header("Attendance Analysis")
col1, col2 = st.columns(2)

with col1:
    st.subheader("Attendance Distribution")
    att_counts = df["Attendance_Label"].value_counts()
    att_fig = px.bar(
        x=att_counts.index, y=att_counts.values,
        color=att_counts.index,
        color_discrete_map={"Always": "#4caf50", "Sometimes": "#ff9800", "Never": "#f44336"},
        labels={"x": "Attendance", "y": "Count"},
        text=att_counts.values
    )
    att_fig.update_layout(showlegend=False, margin=dict(t=30, b=30, l=20, r=20))
    st.plotly_chart(att_fig, use_container_width=True, config={"responsive": True})

with col2:
    st.subheader("Average Grade by Attendance")
    att_grade = df.groupby("Attendance_Label")["Grade"].mean().reindex(["Always", "Sometimes", "Never"])
    att_fig2 = px.bar(
        x=att_grade.index, y=att_grade.values,
        color=att_grade.index,
        color_discrete_map={"Always": "#4caf50", "Sometimes": "#ff9800", "Never": "#f44336"},
        labels={"x": "Attendance", "y": "Average Grade"},
        text=[f"{v:.2f}" for v in att_grade.values]
    )
    att_fig2.update_layout(showlegend=False, margin=dict(t=30, b=30, l=20, r=20))
    st.plotly_chart(att_fig2, use_container_width=True, config={"responsive": True})

st.divider()

# ==============================================================================
# GRADE ANALYSIS
# ==============================================================================
st.header("Grade Analysis")
col1, col2 = st.columns(2)

with col1:
    st.subheader("Grade Distribution")
    grade_fig = px.histogram(df, x="Grade", nbins=20, color_discrete_sequence=["#00bcd4"],
                             marginal="box", labels={"Grade": "Grade", "count": "Students"})
    grade_fig.update_layout(margin=dict(t=30, b=30, l=20, r=20))
    st.plotly_chart(grade_fig, use_container_width=True, config={"responsive": True})

with col2:
    st.subheader("Top 10 Performing Students")
    st.dataframe(
        top_10[["Student_ID", "Grade", "Attendance_Label", "Weekly_Study_Hours", "Sex"]]
        .rename(columns={"Attendance_Label": "Attendance", "Weekly_Study_Hours": "Study Hrs", "Sex": "Sex (1=M)"})
        .reset_index(drop=True),
        use_container_width=True, hide_index=True
    )

st.divider()

# ==============================================================================
# HIGH SCHOOL TYPE ANALYSIS (2-col grid for mobile friendliness)
# ==============================================================================
st.header("High School Type Analysis")
hs_items = list(hs_map.items())
for row_start in range(0, len(hs_items), 2):
    pair = hs_items[row_start:row_start + 2]
    cols = st.columns(len(pair))
    for i, (col, label) in enumerate(pair):
        subset = df[df[col] == 1]
        avg = subset["Grade"].mean()
        passed_n = subset["Passed"].sum()
        prate = passed_n / len(subset) * 100 if len(subset) > 0 else 0
        with cols[i]:
            st.metric(f"{label} HS", f"{avg:.2f}", f"{len(subset)} students")
            st.caption(f"Pass rate: {prate:.1f}%")
            st.caption(f"Avg study hours: {subset['Weekly_Study_Hours'].mean():.1f}")
            st.caption(f"Always attending: {(subset['Attendance']==2).sum()}/{len(subset)}")

st.divider()

# ==============================================================================
# STUDY HABITS IMPACT
# ==============================================================================
st.header("Study Habits Impact")
col1, col2 = st.columns(2)

with col1:
    st.subheader("Grade by Study Habit")
    habits = {"Reading": "Reading", "Notes": "Taking Notes", "Listening_in_Class": "Listening",
              "Project_work": "Projects", "Additional_Work": "Additional Work", "Sports_activity": "Sports"}
    habit_data = []
    for c, label in habits.items():
        yes_avg = df[df[c] == 1]["Grade"].mean()
        no_avg = df[df[c] == 0]["Grade"].mean()
        habit_data.append({"Habit": label, "Yes": yes_avg, "No": no_avg, "Diff": yes_avg - no_avg})
    habit_df = pd.DataFrame(habit_data)
    habit_fig = px.bar(habit_df.melt(id_vars="Habit", value_vars=["Yes", "No"], var_name="Has Habit", value_name="Avg Grade"),
                       x="Habit", y="Avg Grade", color="Has Habit", barmode="group",
                       color_discrete_map={"Yes": "#4caf50", "No": "#f44336"})
    habit_fig.update_layout(margin=dict(t=30, b=30, l=20, r=20))
    st.plotly_chart(habit_fig, use_container_width=True, config={"responsive": True})

with col2:
    st.subheader("Grade by Weekly Study Hours")
    study_avg = df.groupby("Weekly_Study_Hours")["Grade"].mean().reset_index()
    study_fig = px.line(study_avg, x="Weekly_Study_Hours", y="Grade", markers=True,
                        labels={"Weekly_Study_Hours": "Study Hours", "Grade": "Average Grade"})
    study_fig.update_traces(line_color="#9c27b0", line_width=3, marker_size=10)
    study_fig.update_layout(margin=dict(t=30, b=30, l=20, r=20))
    st.plotly_chart(study_fig, use_container_width=True, config={"responsive": True})

st.divider()

# ==============================================================================
# LOW-ATTENDANCE RISK
# ==============================================================================
st.header("Low-Attendance Students (Risk Identification)")
sex_map = {1: "Male", 0: "Female"}
risk_students = df[df["Attendance"] < 2].sort_values("Grade").head(15).copy()
risk_students["Sex"] = risk_students["Sex"].map(sex_map)
risk_students["Risk"] = risk_students.apply(
    lambda r: "HIGH" if r["Attendance"] == 0 and r["Grade"] < 8.0 else "MEDIUM", axis=1
)
st.dataframe(
    risk_students[["Student_ID", "Grade", "Attendance_Label", "Weekly_Study_Hours", "Sex", "Risk"]]
    .rename(columns={"Attendance_Label": "Attendance", "Weekly_Study_Hours": "Study Hrs"})
    .reset_index(drop=True),
    use_container_width=True, hide_index=True
)

st.divider()

# ==============================================================================
# GENDER COMPARISON
# ==============================================================================
st.header("Gender Comparison")
col1, col2 = st.columns(2)

with col1:
    st.subheader("Performance by Gender")
    gender_data = pd.DataFrame({
        "Metric": ["Average Grade", "Avg Study Hours", "Count"],
        "Male": [df[df["Sex"]==1]["Grade"].mean(), df[df["Sex"]==1]["Weekly_Study_Hours"].mean(), int(df["Sex"].sum())],
        "Female": [df[df["Sex"]==0]["Grade"].mean(), df[df["Sex"]==0]["Weekly_Study_Hours"].mean(), total - int(df["Sex"].sum())],
    })
    st.dataframe(gender_data, use_container_width=True, hide_index=True)

with col2:
    st.subheader("Gender by Attendance")
    gender_att = []
    for code, label in att_map.items():
        male_n = ((df["Attendance"] == code) & (df["Sex"] == 1)).sum()
        female_n = ((df["Attendance"] == code) & (df["Sex"] == 0)).sum()
        gender_att.append({"Attendance": label, "Male": male_n, "Female": female_n})
    st.dataframe(pd.DataFrame(gender_att), use_container_width=True, hide_index=True)

# ==============================================================================
# FOOTER
# ==============================================================================
st.divider()
st.caption("Student Performance Dashboard | Training Set | Data Science Project")

import pandas as pd
import numpy as np

# Load data
df = pd.read_csv('student..prediction.csv')

print(f"Original shape: {df.shape}")

# 1. TYPOGRAPHIC ERRORS IN COLUMN HEADERS
df = df.rename(columns={'A6itional_Work': 'Additional_Work'})


# 2. FORMAT CONVERSIONS (Text to Numeric)
df['Scholarship'] = df['Scholarship'].str.replace('%', '', regex=False)
df['Scholarship'] = df['Scholarship'].astype(float) / 100

# 3. INVALID / INCONSISTENT DATA ENTRIES

binary_cols = ['Notes', 'Listening_in_Class']
for col in binary_cols:
    mode_val = df[col].mode()[0]
    df[col] = df[col].apply(lambda x: mode_val if str(x).strip() in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10'] else x)

df['Attendance'] = df['Attendance'].apply(
    lambda x: df['Attendance'].mode()[0] if str(x).strip() in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10'] else x
)

# 4. REMOVE DUPLICATE STUDENT IDs
before = len(df)
df = df.drop_duplicates(subset='Student_ID', keep='first')
print(f"Dropped {before - len(df)} duplicate Student_ID rows")

# 5. CATEGORICAL DATA ENCODING
binary_map = {'Yes': 1, 'No': 0, 'Male': 1, 'Female': 0}
for col in ['Additional_Work', 'Sports_activity', 'Reading', 'Notes', 'Listening_in_Class', 'Project_work', 'Sex']:
    df[col] = df[col].map(binary_map)

df = pd.get_dummies(df, columns=['High_School_Type', 'Transportation'], dtype=int)

attendance_map = {'Never': 0, 'Sometimes': 1, 'Always': 2}
df['Attendance'] = df['Attendance'].map(attendance_map)

#SAVE
print(f"\nCleaned shape: {df.shape}")
print(f"\nColumn dtypes:\n{df.dtypes}")
print(f"\nScholarship unique values: {df['Scholarship'].unique()}")
print(f"Attendance unique values:  {df['Attendance'].unique()}")
print(f"\nSample rows:\n{df.head()}")

df.to_csv('student_prediction_cleaned.csv', index=False)
print("\nSaved to: student_prediction_cleaned.csv")

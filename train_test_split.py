import pandas as pd

# Load cleaned data
df = pd.read_csv("student_prediction_cleaned.csv")

print(f"Full dataset shape: {df.shape}")

# Split 80/20 using pandas
train = df.sample(frac=0.8, random_state=42)
test = df.drop(train.index)

print(f"Training set   : {train.shape}")
print(f"Test set       : {test.shape}")

# Save splits
train.to_csv("train.csv", index=False)
test.to_csv("test.csv", index=False)

print("\nSaved to: train.csv, test.csv")

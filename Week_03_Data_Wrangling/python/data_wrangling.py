
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

base_path = Path(__file__).resolve().parent.parent
file_path = base_path / "data" / "data.csv"
output_path = base_path / "outputs"

output_path.mkdir(exist_ok=True)

df = pd.read_csv(file_path)

print("\n========== ORIGINAL DATASET ==========")
print(df.head())
print("\nDataset Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Rows:", df.duplicated().sum())


print("\n========== HANDLING MISSING VALUES ==========")

df["Calories"] = df["Calories"].fillna(df["Calories"].median())

df["Date"] = df["Date"].astype("string").str.replace("'", "", regex=False).str.strip()

df["Date"] = pd.to_datetime(
    df["Date"],
    format="mixed",
    errors="coerce"
)

df = df.dropna(subset=["Date"])

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())


print("\n========== REMOVING DUPLICATES ==========")

df = df.drop_duplicates()

print("Duplicate Rows After Cleaning:", df.duplicated().sum())


print("\n========== FILTERING ROWS ==========")

df = df[
    (df["Duration"] > 0) &
    (df["Duration"] <= 120) &
    (df["Pulse"] > 0) &
    (df["Calories"] > 0)
]

print("\nFiltered Dataset:")
print(df.head())
print("\nFiltered Dataset Shape:", df.shape)


print("\n========== CREATING NEW COLUMNS ==========")

df["Calories_Per_Minute"] = df["Calories"] / df["Duration"]

df["Heart_Rate_Category"] = df["Pulse"].apply(
    lambda x: "High" if x >= 110 else "Normal"
)

df["Month"] = df["Date"].dt.month

print("\nDataset With New Columns:")
print(df.head())


print("\n========== FINAL DATASET INFORMATION ==========")

print(df.info())

print("\nFinal Missing Values:")
print(df.isnull().sum())

print("\nFinal Dataset Shape:")
print(df.shape)


print("\n========== SAVING CLEANED DATASET ==========")

cleaned_file = output_path / "cleaned_data.csv"

df.to_csv(cleaned_file, index=False)

print("Cleaned dataset saved successfully!")
print(cleaned_file)




plt.figure(figsize=(10, 5))

plt.scatter(df["Duration"], df["Calories"])

plt.title("Exercise Duration vs Calories Burned")
plt.xlabel("Duration (Minutes)")
plt.ylabel("Calories Burned")

plt.grid(True)

plt.savefig(output_path / "duration_vs_calories.png")

plt.show()


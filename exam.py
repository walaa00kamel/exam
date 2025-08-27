import pandas as pd
import numpy as np

# create the data.
data = {
    "Transaction_ID": [1001, 1002, 1003, 1004, 1005, 1006],
    "Customer_Name": ["Ahmed Ali", "Sara Omar", "Ali Saleh", "Nada Hassan", "Omar Khalid", "Ahmed Ali"],
    "Age": [28, np.nan, 35, 42, np.nan, 28],
    "Email": ["ahmed@mail.com", "sara@mail.com", np.nan, "nada@mail.com", "omar@mail.com", "ahmed@mail.com"],
    "Join_Date": ["2025-01-10", "2025-02-15", "2025-03-20", np.nan, "2025-05-05", "2025-01-10"],
    "Total_Purchase": [250, 300, 150, 400, np.nan, 250]
}

# Convert the data into a DataFrame.
df = pd.DataFrame(data)

# answer q1
# convert join_Data column to datetime.
df["Join_Date"] = pd.to_datetime(df["Join_Date"], errors="coerce")

# answer q2
# Identify rows with more than one missing value.
rows = df[df.isnull().sum(axis=1) > 1]
print(rows, "\n")

# answer q3
# Get number of columns and data types.
print("Table info: ")
print(df.info(), "\n")

# answer q4
# Check number of missing values in each column.
print(df.isnull().sum(), "\n")

# answer q5
# Select rows where Age is greater than 30.
print(df[df["Age"] < 30], "\n")

# answer q6
# Drop rows with any missing values.
no_nulls = df.dropna()
print(len(no_nulls), "\n")

# answer q7
# Replace missing values in Age with the mean age.
df["Age"].fillna(df["Age"].mean(), inplace=True)

# answer q8
# Replace missing values in Total_Purchase with 0.
df["Total_Purchase"].fillna(0, inplace=True)

# answer q9
# Remove duplicate rows.
no_duplicate = df.drop_duplicates()

# answer q10
# Find duplicate rows before removing them.
duplicates = df[df.duplicated()]
print("Table after cleaning:\n", no_duplicate)

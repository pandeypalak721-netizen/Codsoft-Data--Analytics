# DATA CLEANING AND PREPROCESSING

# Import Required Libraries
import pandas as pd
import numpy as np

# 1 Import a dataset and inspect its structure
print("--- Step 1: Loading Dataset ---")
# Loading the standard Titanic dataset from online source
url = "https://raw.githubusercontent.com"
df = pd.read_csv(url)

# display the first 5 rows of the dataset
print("\nFirst 5 rows of the dataset:")
print(df.head())

# 2. Indentify missing values and duplicate records
print("\n--- Step 2: Identifying Issues ---")
print("\nMissing Values in Each Column:")
print(df.isnull().sum())

print("\nnumber of Duplicate Records:", df.duplicated().sum())

# 3. Clean the Dataset (e.g., handle missing values, remove duplicates, etc.)
print("\n--- Step 3: Cleaning Dataset ---")

# (A) Handling Missing Values
# Fill missing values in 'Age' column with the median age
df['Age'] = df['Age'].fillna(df['Age'].median()[0])

# Drop 'Cabin' column due to an excessive number of missing values
df = df.drop(columns=['Cabin'])

# (B) Remove Duplicate Records if any exist
df = df.drop_duplicates()

# (C) Correcting data type (Converting age from float to integer
df['Age'] = df['Age'].astype(int)

# 4. Final inspection after cleaning process
print("\n--- Step 4: Verification after Cleaning ---")
print("\nMissing values Remaining:")
print(df.isnull().sum())

print("\nFinal dataset shape:", df.shape)

# 5. Bonus: Save the cleaned dataset to a new CSV file
df.to_csv("cleaned_titanic_dataset.csv", index=False)
print("\nSuccess: Cleaned dataset saved as 'cleaned_titanic_dataset.csv'!")
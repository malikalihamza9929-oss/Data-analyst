import pandas as pd

# -------------------------------
# 1. Create a DataFrame
# -------------------------------
data = {
    'Name': ['Ali', 'Aisha', 'Hamza', 'Sara', 'Usman'],
    'Age': [22, 25, None, 19, 30],
    'City': ['Lahore', 'Karachi', 'Lahore', 'Islamabad', 'Karachi'],
    'Salary': [50000, 65000, 48000, None, 70000]
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)
print("\n")

# -------------------------------
# 2. Check missing values
# -------------------------------
print("Missing Values:")
print(df.isnull().sum())
print("\n")

# -------------------------------
# 3. Fill missing values
# -------------------------------
df['Age'] = df['Age'].fillna(df['Age'].mean())       # Fill missing Age
df['Salary'] = df['Salary'].fillna(df['Salary'].mean()) # Fill missing Salary
print("After Filling Missing Values:")
print(df)
print("\n")

# -------------------------------
# 4. Add new column
# -------------------------------
df['Bonus'] = df['Salary'] * 0.10
print("After Adding Bonus Column:")
print(df)
print("\n")

# -------------------------------
# 5. Filter Data (Age > 22)
# -------------------------------
filtered_df = df[df['Age'] > 22]
print("Filtered Data (Age > 22):")
print(filtered_df)
print("\n")

# -------------------------------
# 6. Sorting by Salary
# -------------------------------
sorted_df = d_


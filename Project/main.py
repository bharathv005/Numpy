import pandas as pd
import numpy as np

df = pd.read_csv('employees.csv')
print(df.head())

## Handling missing values
#print(df.isnull().sum())

df['Gender'].fillna('Male', inplace=True)
df['Team'].fillna('Software', inplace=True)
df['First Name'].fillna('John', inplace=True)
df['Senior Management'].fillna(False, inplace=True)

# df['Salary (INR)'].fillna(df['Salary (INR)'].mean(), inplace=True)

# print(df.head())

# print(df.isnull().sum())

# df.replace([np.inf, -np.inf], np.nan, inplace=True)

# df.fillna(df.mean(), inplace=True)

## Drop duplicate rows
df.drop_duplicates(inplace=True)

#Replace negative salaries with mean salary
#df['Salary'] = np.where(df['Salary'] < 0, df['Salary'].mean(), df['Salary])'])


df.to_csv('employees_cleaned.csv', index=False)

print("Data cleaning completed and saved to employees_cleaned.csv")
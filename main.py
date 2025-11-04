# main.py
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Load dataset
df = pd.read_csv(r"C:\road_accident_project\road_accident_data_2020.csv")

print("✅ Dataset Loaded Successfully!")
print(df.head())

# 2. Data Cleaning
df.dropna(inplace=True)
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# 3. EDA

# Distribution across cities
plt.figure(figsize=(12, 6))
sns.countplot(y='Million Plus Cities', data=df, order=df['Million Plus Cities'].value_counts().index)
plt.title('Distribution of Road Accidents in Million-Plus Cities')
plt.xlabel('Number of Accidents')
plt.ylabel('Cities')
plt.show()

# Distribution by cause category
plt.figure(figsize=(10, 6))
sns.countplot(y='Cause category', data=df, order=df['Cause category'].value_counts().index)
plt.title('Distribution of Accident Causes')
plt.xlabel('Number of Accidents')
plt.ylabel('Cause Category')
plt.show()

# Distribution by subcategory
plt.figure(figsize=(10, 8))
sns.countplot(y='Cause Subcategory', data=df, order=df['Cause Subcategory'].value_counts().index)
plt.title('Detailed Analysis by Cause Subcategory')
plt.xlabel('Number of Accidents')
plt.ylabel('Cause Subcategory')
plt.show()

# Outcomes
plt.figure(figsize=(8, 5))
sns.countplot(x='Outcome of Incident', data=df, order=df['Outcome of Incident'].value_counts().index)
plt.title('Outcome of Road Accidents')
plt.xlabel('Outcome')
plt.ylabel('Number of Incidents')
plt.show()

# Causes vs Outcomes
outcome_vs_cause = df.groupby(['Cause category', 'Outcome of Incident'])['Count'].sum().unstack()
outcome_vs_cause.plot(kind='bar', stacked=True, figsize=(12, 8))
plt.title('Accident Causes vs Outcomes')
plt.xlabel('Cause Category')
plt.ylabel('Number of Incidents')
plt.show()

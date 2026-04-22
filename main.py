import pandas as pd

df = pd.read_csv('data/data.csv')
# print(df.head())

# print(df.info())

#print(df.columns)

# Fraud vs Non-Fraud Distribtion

#print(df['is_fraud'].value_counts())

#print(df.columns)

#df['Is_Fraud']
#df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
#print(df.columns)

#print(df.head())

#print(df.columns)
#print(df.head())

#print(df['Is_Fraud'].value_counts())

#print(df.describe())

#print(df.isnull().sum())

#print(df.duplicated().sum())

df.groupby('column').mean()

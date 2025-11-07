import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ai_job_dataset.csv")
print(df.head())
print(df.columns)

df.info()
df = df[['job_title', 'salary_usd', 'experience_level', 'employment_type', 'company_location', 'company_size']]
df = df.dropna()

df['job_title'] = df['job_title'].str.lower()
df['company_location'] = df['company_location'].str.lower()
df['experience_level'] = df['experience_level'].str.lower()

df = df[(df['salary_usd'] > 1000) & (df['salary_usd'] < 500000)]

keywords = ['ai', 'machine learning', 'deep learning', 'data']
df['ai_related'] = df['job_title'].apply(lambda x: any(k in x for k in keywords))

print(df.head())
print(df['ai_related'].value_counts())

df.to_csv("cleaned_ai_jobs.csv", index=False)


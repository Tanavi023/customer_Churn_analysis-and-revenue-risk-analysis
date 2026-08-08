import pandas as pd
import numpy as np

print("--> 1. Fetching raw churn dataset...")
url = "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"
df = pd.read_csv(url)

print("--> 2. Performing data cleaning...")
# Drop non-analytical ID
df.drop(columns=['customerID'], inplace=True, errors='ignore')

# Fix whitespace/empty values in TotalCharges
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'].str.strip(), errors='coerce')
df['TotalCharges'].fillna(df['TotalCharges'].median(), inplace=True)

# Binary target flag (Numerical format makes DAX calculations much easier!)
df['ChurnNum'] = df['Churn'].map({'Yes': 1, 'No': 0})

print("--> 3. Feature engineering (Tenure Cohorts)...")
bins = [0, 12, 24, 48, 72]
labels = ['0-1 Yrs', '1-2 Yrs', '2-4 Yrs', '4+ Yrs']
df['TenureCohort'] = pd.cut(df['tenure'], bins=bins, labels=labels, include_lowest=True)

print("--> 4. Exporting processed dataset for Power BI...")
output_filename = "processed_churn_data.csv"
df.to_csv(output_filename, index=False)

print(f"SUCCESS! Clean file exported as: {output_filename}")
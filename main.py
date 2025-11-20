import pandas as pd

# Creating DataFrames
df_yearly = pd.read_csv('data/annual_deaths_by_clinic.csv')
df_monthly = pd.read_csv('data/monthly_deaths.csv')


# Challenge 1: Preliminary Data Exploration
# What is the shape of df_yearly and df_monthly? How many rows and columns?
print('The shape of DataFrames: ')
print(f'df_yearly: {df_yearly.shape}')
print(f'df_monthly: {df_monthly.shape}')
# What are the column names?

# Which years are included in the dataset?

# Are there any NaN values or duplicates?

# What were the average number of births that took place per month?

# What were the average number of deaths that took place per month?
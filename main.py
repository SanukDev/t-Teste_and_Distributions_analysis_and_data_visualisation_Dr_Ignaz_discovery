import pandas as pd

# Creating DataFrames
df_yearly = pd.read_csv('data/annual_deaths_by_clinic.csv')
df_monthly = pd.read_csv('data/monthly_deaths.csv')


# Challenge 1: Preliminary Data Exploration
print('Let`s use the info() function to collect some information ')
print('Information of df_yearly')
print(df_yearly.info())
print('Information of df_monthly')
print(df_monthly.info())
# What is the shape of df_yearly and df_monthly? How many rows and columns?
print('The shape of DataFrames: ')
print(f'df_yearly: {df_yearly.shape}')
print(f'df_monthly: {df_monthly.shape}')
# What are the column names?
print('Columns name in df_yearly')
for column in df_yearly:
    print(column)

print('Columns name in df_monthly')
for column in df_monthly:
    print(column)
# Which years are included in the dataset?
print('Years included are: ')
print(df_yearly['year'].value_counts())

# Are there any NaN values or duplicates?
print(f'NaN values in df_yearly: ')
print(df_yearly.isna().sum())
print('Duplicated values in df_yearly: ')
print(df_yearly.duplicated().sum())
print('NaN values in df_monthly: ')
print(df_monthly.isna().sum())
print('Duplicated values in df_monthly: ')
print(df_monthly.duplicated().sum())
# What were the average number of births that took place per month?
# What were the average number of deaths that took place per month?
print(df_yearly.describe())
print(df_monthly.describe())
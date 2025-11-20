import pandas as pd
import matplotlib.pyplot as plt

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

# Challenge 2
# Using the annual data, calculate the percentage of women giving birth who died throughout the 1840s at the hospital.
prob = df_yearly['deaths'].sum() / df_yearly['births'] * 100
print(f'Chances of dying in the 1840s in Vienna {prob[:3]}%')



# Challenge 3: Visualise the Total Number of Births 🤱 and Deaths 💀 over Time
# Create a Matplotlib chart with twin y-axes. It should look something like this:

plt.figure(figsize=(14,8), dpi=200)
plt.title('Total number of Monthly Births and Deaths', fontsize=18)

ax1 = plt.gca()
ax2 = ax1.twinx()

ax1.grid(color='gray', linestyle='--')
ax1.plot(df_monthly['date'], df_monthly['births'], color='skyblue', linewidth=3)

ax2.plot(df_monthly['date'], df_monthly['deaths'], color='crimson', linewidth=2, linestyle='--')

plt.show()
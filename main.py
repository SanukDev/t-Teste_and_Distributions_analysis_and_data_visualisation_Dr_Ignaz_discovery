import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import numpy as np
import scipy.stats as stats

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

# plt.figure(figsize=(14,8), dpi=200)
# plt.title('Total number of Monthly Births and Deaths', fontsize=18)
#
# ax1 = plt.gca()
# ax2 = ax1.twinx()
#
# ax1.grid(color='gray', linestyle='--')
# ax1.plot(df_monthly['date'], df_monthly['births'], color='skyblue', linewidth=3)
#
# ax2.plot(df_monthly['date'], df_monthly['deaths'], color='crimson', linewidth=2, linestyle='--')

# plt.show()

# Challenge 1: The Yearly Data Split by Clinic

line_births = px.line(df_yearly, x='year', y='births', color='clinic', title="Total Yearly Birth by Clinic")
line_deaths = px.line(df_yearly, x='year', y='deaths', color='clinic',title='Total Yearly Deaths by Clinic')
# line_deaths.

# Challenge 2: Calculate the Proportion of Deaths at Each Clinic
df_yearly['pct_deaths'] = df_yearly.deaths / df_yearly.births * 100

clinic_1 = df_yearly[df_yearly['clinic'] == 'clinic 1']
avg_clinic_1 = clinic_1.deaths / clinic_1.births * 100
print(f'The average in clinic 1 is: {avg_clinic_1}')

clinic_2 = df_yearly[df_yearly['clinic'] == 'clinic 2']
avg_clinic_2 = clinic_2.deaths / clinic_2.births * 100
print(f'The average in clinic 2 {avg_clinic_2}')

line_by_clinic = px.line(df_yearly, x='year', y='pct_deaths', color='clinic')
# line_by_clinic.show()

# Challenge 1: The Effect of Handwashing
# Add a column called "pct_deaths" to df_monthly that has the percentage of deaths per birth for each row.
df_monthly['pct_deaths'] = df_monthly.deaths / df_monthly.births * 100
# Create two subsets from the df_monthly data: before and after Dr Semmelweis ordered washing hand.
before_washing = df_monthly[df_monthly.date < '1846-01-01']
after_washing = df_monthly[df_monthly.date >= '1846-01-01']
# Calculate the average death rate prior to June 1846.
# Calculate the average death rate after June 1846.
bw_rate = before_washing.deaths / before_washing.births * 100
aw_rate = after_washing.deaths / after_washing.births * 100
print(f' average before washing hands: {bw_rate} ')
print(f'Average after washing hands: {aw_rate}')


# Create a DataFrame that has the 6-month rolling average death rate prior to mandatory handwashing.
roll_df = before_washing.set_index('date')
roll_df = roll_df.rolling(window=6).mean()


# Challenge 3: Highlighting Subsections of a Line Chart
# Copy-paste and then modify the Matplotlib chart from before to plot the monthly death rates
# (instead of the total number of births and deaths). The chart should look something like this:

plt.figure(figsize=(14, 8), dpi=200)
plt.title('Percentage of Monthly Deaths over Time', fontsize=18)
plt.yticks(fontsize=14)
plt.xticks(fontsize=14, rotation=45)

plt.ylabel('Percentage of Deaths', color='crimson', fontsize=18)

plt.grid(color='grey', linestyle='--')

ma_line, = plt.plot(roll_df.index,
                    roll_df.pct_deaths,
                    color='crimson',
                    linewidth=3,
                    linestyle='--',
                    label='6m Moving Average')
bw_line, = plt.plot(before_washing.date,
                    before_washing.pct_deaths,
                    color='black',
                    linewidth=1,
                    linestyle='--',
                    label='Before Handwashing')
aw_line, = plt.plot(after_washing.date,
                    after_washing.pct_deaths,
                    color='skyblue',
                    linewidth=3,
                    marker='o',
                    label='After Handwashing')

plt.legend(handles=[ma_line, bw_line, aw_line],
           fontsize=18)

# plt.show()

# What was the average percentage of monthly deaths before handwashing (i.e., before June 1847)?
# What was the average percentage of monthly deaths after handwashing was made obligatory?
# By how much did handwashing reduce the average chance of dying in childbirth in percentage terms?
# How do these numbers compare to the average for all the 1840s that we calculated earlier?
# How many times lower are the chances of dying after handwashing compared to before?

avg_prob_before = before_washing.pct_deaths.mean() * 100
print(f'Chance of death during childbirth before handwashing: {avg_prob_before}%.')

avg_prob_after = after_washing.pct_deaths.mean() * 100
print(f'Chance of death during childbirth AFTER handwashing: {avg_prob_after}%.')

mean_diff = avg_prob_before - avg_prob_after
print(f'Handwashing reduced the monthly proportion of deaths by {mean_diff}%!')

times = avg_prob_before / avg_prob_after
print(f'This is a {times}x improvement!')

# Challenge 2: Using Box Plots to Show How the Death Rate Changed Before and After Handwashing

df_monthly['washing_hands'] = np.where(df_monthly.date < '1846-01-01', 'No', 'Yes')

box = px.box(df_monthly,
             x='washing_hands',
             y='pct_deaths',
             color='washing_hands',
             title='How Have the Stats Changed with Handwashing?')

box.update_layout(xaxis_title='Washing Hands?',
                  yaxis_title='Percentage of Monthly Deaths', )

# box.show()

hist = px.histogram(df_monthly,
                    x='pct_deaths',
                    color='washing_hands',
                    nbins=30,
                    opacity=0.6,
                    barmode='overlay',
                    histnorm='percent',
                    marginal='box', )

hist.update_layout(xaxis_title='Proportion of Monthly Deaths',
                   yaxis_title='Count', )

# hist.show()

t_stat, p_value = stats.ttest_ind(a=before_washing.pct_deaths,
                                  b=after_washing.pct_deaths)
print(f'p-palue is {p_value:.10f}')
print(f't-statstic is {t_stat:.4}')

import pandas as pd
import matplotlib.pyplot as plt
import calendar
import seaborn as sns

# Read CSV file
df_shootings = pd.read_csv("Datasets/Shootings_(2006-Present)_20261205.csv")
df_offenders = pd.read_csv("Datasets/Shooting_Offenders_(2006-Present)_20261205.csv")
df_victims = pd.read_csv("Datasets/Shooting_Victims_(2006-Present)_20261205.csv")

# Display all data from dataset
print("DataFrame 1: Shooting Data")
print(df_shootings)
print("\nDataFrame 2: Offenders Data")
print(df_offenders)
print("\nDataFrame 3: Victims Data")
print(df_victims)

# Display the first 5 rows
print(f"DataFrame 1: Shooting Data\n{df_shootings.head()}")
print(f"\nDataFrame 2: Offenders Data\n{df_offenders.head()}")
print(f"\nDataFrame 3: Victims Data\n{df_victims.head()}")

# Display info of each dataframes
print(f"DataFrame 1: Shooting Data\n{df_shootings.info()}")
print(f"\nDataFrame 2: Offenders Data\n{df_offenders.info()}")
print(f"\nDataFrame 3: Victims Data\n{df_victims.info()}")

# Get column names
print(f"DataFrame 1: Shooting Data\n{df_shootings.columns}")
print(f"\nDataFrame 2: Offenders Data\n{df_offenders.columns}")
print(f"\nDataFrame 3: Victims Data\n{df_victims.columns}")

# Get number of rows and columns
print(f"DataFrame 1: Shooting Data\n{df_shootings.shape}")
print(f"\nDataFrame 2: Offenders Data\n{df_offenders.shape}")
print(f"\nDataFrame 3: Victims Data\n{df_victims.shape}")

############################################################################################

# Are shooting incidents increasing or decreasing in NYC over the years?

# Convert date clumn to datetime
df_shootings['OCCUR_DATE'] = pd.to_datetime(df_shootings["OCCUR_DATE"])

# Extract the year
df_shootings['YEAR'] = df_shootings['OCCUR_DATE'].dt.year

# Count shooting incidents per year
yearly_shootings = df_shootings.groupby('YEAR')['INCIDENT_KEY'].nunique().reset_index()

yearly_shootings.columns = ['Year', 'Number of Shooting Incidents']

print(yearly_shootings)

# Visualize the yearly trend
plt.figure(figsize=(12,6))

plt.plot(
    yearly_shootings['Year'],
    yearly_shootings['Number of Shooting Incidents'],
    marker='o',
    color='red',
    linewidth=2
)

plt.title('NYC Shooting Incidents Over the Years', fontsize=14)
plt.xlabel('Year')
plt.ylabel('Number of Shooting Incidents')
plt.grid(True, linestyle='--', alpha=0.5)

plt.xticks(yearly_shootings['Year'], rotation=45)
plt.tight_layout()
plt.show()

# Calcuate the percenetage change

first_year = yearly_shootings.iloc[0]
last_year = yearly_shootings.iloc[-1]

percentage_change = (
    (last_year['Number of Shooting Incidents'] - 
     first_year['Number of Shooting Incidents'])
     / first_year['Number of Shooting Incidents']
) * 100

print(f"Percentage change: {percentage_change:.2f}%")

print(df_shootings['OCCUR_DATE'].min(), df_shootings['OCCUR_DATE'].max())

#####################################################################

# Which months have the highest number of shooting incidents?

# Extract the month
df_shootings['MONTH'] = df_shootings['OCCUR_DATE'].dt.month

# Count Shooting incidents by month
monthly_shootings = df_shootings.groupby('MONTH')['INCIDENT_KEY'].nunique().reset_index()

monthly_shootings.columns = ['Month', 'Number of Shooting Incidents']

print(monthly_shootings.sort_values(by='Number of Shooting Incidents', ascending=False))

#Visualize the results

monthly_shootings['Month_Name'] = monthly_shootings['Month'].apply(lambda x: calendar.month_name[x])

monthly_shootings = monthly_shootings.sort_values('Month')

plt.figure(figsize=(12,6))

plt.bar(
    monthly_shootings['Month_Name'],
    monthly_shootings['Number of Shooting Incidents'],
    color='steelblue'
)

plt.title('NYC Shooting Incidents by Month')
plt.xlabel('Month')
plt.ylabel('Number of Shooting Incidents')
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--',alpha=0.5)
plt.tight_layout()
plt.show()

# Identify the month with the highest incidents
highest_month = monthly_shootings.loc[monthly_shootings['Number of Shooting Incidents'].idxmax()]

print(f"Month wiht the highest incidents:{highest_month['Month_Name']}")
print(f"Number of incidents: {highest_month['Number of Shooting Incidents']}")

print(df_shootings['OCCUR_DATE'].min(), df_shootings['OCCUR_DATE'].max())

##############################################################################

# What hours of the day have the highest shooting frequency?

# Extract the hour
df_shootings['HOUR'] = pd.to_datetime(df_shootings['OCCUR_TIME'], format='%H:%M:%S').dt.hour

# Count shooting incidents by hour
hourly_shootings = df_shootings.groupby('HOUR')['INCIDENT_KEY'].nunique().reset_index()

hourly_shootings.columns = ['Hour', 'Number of Shooting Incidents']

print(hourly_shootings.sort_values(by='Number of Shooting Incidents', ascending=False))

# Visualize the results
plt.figure(figsize=(12,6))

plt.bar(hourly_shootings['Hour'], hourly_shootings['Number of Shooting Incidents'], color='steelblue')

plt.title('NYC Shooting Incidents by Hour of Day')
plt.xlabel('Hour of Day (14-hour format)')
plt.ylabel('Number of Shooting Incidents')
plt.xticks(range(24))
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()

# Idntify the busiest hour
busiest_hour = hourly_shootings.loc[
    hourly_shootings['Number of Shooting Incidents'].idxmax()
]

print(f"Hour with highest shooting frequency: {busiest_hour['Hour']}:00")

print(f"Number of incidents: {busiest_hour['Number of Shooting Incidents']}")

#######################################################################################

# Which boroughs have the highest number of shooting incidents?

# Count shooting incidents by borough
borough_shootings = df_shootings.groupby('BORO')['INCIDENT_KEY'].nunique().reset_index()

borough_shootings.columns = ['Borough', 'Number of Shooting Incidents']

print(borough_shootings.sort_values(by='Number of Shooting Incidents', ascending=False))

# Visualize the results
plt.figure(figsize=(10,6))

plt.bar(
    borough_shootings['Borough'],
    borough_shootings['Number of Shooting Incidents'],
    color='steelblue'
)

plt.title('NYC Shooting Incidents by Borough, fontsize=14')
plt.xlabel('Borough')
plt.ylabel('Number of Shooting Incidents')
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()

# Identify the borough with the highest number of incidents
highest_borough = borough_shootings.loc[
    borough_shootings['Number of Shooting Incidents'].idxmax()
]

print(f"Borough with the highest incidents: {highest_borough['Borough']}")

print(f"Number of incidents:  {highest_borough['Number of Shooting Incidents']}")

#####################################################################################

# Which police precincts report the most incidents?

# Count shooting incidents by precinct
precinct_shootings = df_shootings.groupby('PRECINCT')['INCIDENT_KEY'].nunique().reset_index()

precinct_shootings.columns = ['Precinct', 'Number of Shooting Incidents']

# Sort form highest to lowest
precinct_shootings = precinct_shootings.sort_values(
    by='Number of Shooting Incidents',
    ascending=False
)

print(precinct_shootings)

# Display the top 10 precincts
top_10_precincts = precinct_shootings.head(10)

print(top_10_precincts)

#Visualize the top 10 precincts
plt.figure(figsize=(10,6))

plt.barh(
    top_10_precincts['Precinct'].astype(str),
    top_10_precincts['Number of Shooting Incidents'],
    color='steelblue'
)

plt.title('Top 10 NYC Police Precincts by Shooting Incidents')
plt.xlabel('Number of Shooting Incidents')
plt.ylabel('Police Precinct')

plt.gca().invert_yaxis()
plt.grid(axis='x', linestyle='--', alpha=0.5)

plt.tight_layout()
plt.show()

# Identify the precinct with the highest number of incidents
hightest_precinct = precinct_shootings.iloc[0]

print(f"Precinct with the most incidents: {hightest_precinct['Precinct']}")
print(f"Number of incidents: {hightest_precinct['Number of Shooting Incidents']}")

#####################################################################################

# How have shooting hotspots changed over time?

# Extract the year
df_shootings['YEAR'] = df_shootings['OCCUR_DATE'].dt.year

# Count shooting incidents by precinct and year
yearly_hotspots = (
    df_shootings.groupby(['YEAR', 'PRECINCT'])['INCIDENT_KEY'].nunique().reset_index()
)

yearly_hotspots.columns = [
    'Year',
    'Precinct',
    'Number of Shooting Incidents'
]

print(yearly_hotspots.head())

# Identify the top 5 hospot precincts for each year

top_hotspots = (
    yearly_hotspots.sort_values(
        ['Year', 'Number of Shooting Incidents'],
        ascending=[True, False]
    ).groupby('Year').head(5)
)

print(top_hotspots)

# Visualize how hotspots change over time

hotspot_pivot = yearly_hotspots.pivot(
    index='Precinct',
    columns='Year',
    values='Number of Shooting Incidents'
).fillna(0)

plt.figure(figsize=(14,10))

sns.heatmap(
    hotspot_pivot,
    cmap='Reds',
    linewidths=0.3,
    annot=False
)

plt.title('NYC Shooting Hotspots by Precinct Over Time')
plt.xlabel('Year')
plt.ylabel('Police Precinct')

plt.tight_layout()
plt.show()

# Compare the top hotspots across years

# Identify the five precincts with the highest total incidents
top_5 = (yearly_hotspots.groupby('Precinct')['Number of Shooting Incidents'].sum().nlargest(5).index)

# Filter the yearly data
top_5_trends = yearly_hotspots[yearly_hotspots['Precinct'].isin(top_5)]

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=top_5_trends,
    x='Year',
    y='Number of Shooting Incidents',
    hue='Precinct',
    marker='o',
    palette='tab10'
)

plt.title('Shooting Incident Trends in Top 5 NYC Hotspot Precincts')
plt.xlabel('Year')
plt.ylabel('Number of Shooting Incidents')
plt.xticks(sorted(top_5_trends['Year'].unique().astype(int)))
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()

##########################################################################

# Which neighborhoods experienced the largest decrease or increase in shootings?

# Check the years available
print(sorted(df_shootings['YEAR'].unique()))

# Count incidents by precinct and year
precinct_yearly = (df_shootings.groupby(['YEAR', 'PRECINCT'])['INCIDENT_KEY'].nunique().reset_index())

precinct_yearly.columns = [
    'Year',
    'Precinct',
    'Shooting Incidents'
]

# Compare the first and last years

start_year = 2006
end_year = 2026

precinct_comparison = precinct_yearly.pivot(
    index='Precinct',
    columns='Year',
    values='Shooting Incidents'
).fillna(0)

precinct_comparison['Change'] = (precinct_comparison[end_year] - precinct_comparison[start_year])

precinct_comparison = precinct_comparison.reset_index()

print(precinct_comparison.head())

# Identitfy the largesst Increases and decreases

# Top 10 Precincts with the largest increases
largest_increases = precinct_comparison.sort_values(
    by='Change',
    ascending=False
).head(10)

print("Top 10 Precincts with the Largest Increase:")
print(largest_increases[['Precinct', 'Change']])

# Top 10 Precincts with the largest decreases
largest_decreases = precinct_comparison.sort_values(
    by='Change',
    ascending=True
).head(10)

print("Top 10 Precincts with the Largest Decrease:")
print(largest_decreases[['Precinct', 'Change']])

# Visualize the changes

fig, axes = plt.subplots(1, 2, figsize=(15, 7))

# Largest increases
axes[0].barh(
    largest_increases['Precinct'].astype(str),
    largest_increases['Change'],
    color='tomato'
)

axes[0].set_title('Top 10 Largest Increases')
axes[0].set_xlabel('Change in Shooting Incidents')
axes[0].invert_yaxis()

# Largest decreases
axes[1].barh(
    largest_decreases['Precinct'].astype(str),
    largest_decreases['Change'],
    color='steelblue'
)

axes[1].set_title('Top 10 Largest Decreases')
axes[1].set_xlabel('Change in Shooting Incidents')
axes[1].invert_yaxis()

plt.suptitle(
    f'Changes in NYC Shooting Incidents ({start_year}-{end_year})'
)

plt.tight_layout()
plt.show()

################################################################

# What is the distribution of victim age?

# Count victims by age group
age_distribution = df_victims['VICTIM_AGE_GROUP'].value_counts().reset_index()

age_distribution.columns = ['Age Group', 'Number of Victims']

# Cleanup by removing UNKOWN and ERROR
age_distribution = age_distribution[
    ~age_distribution['Age Group'].isin(['UNKNOWN', 'ERROR', '1022'])
]

print(age_distribution)

# Calculate percentages
age_distribution['Percentage'] = (
    age_distribution['Number of Victims'] /
    age_distribution['Number of Victims'].sum()
) * 100

print(age_distribution.round(2))

# Visualize the age distribution
plt.figure(figsize=(10, 6))

plt.bar(
    age_distribution['Age Group'],
    age_distribution['Number of Victims'],
    color='steelblue'
)

plt.title('Distribution of Shooting Victims by Age Group')
plt.xlabel('Victim Age Group')
plt.ylabel('Number of Victims')
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.5)

plt.tight_layout()
plt.show()

# Visualize the percentage distribution
plt.figure(figsize=(9, 7))

plt.pie(
    age_distribution['Number of Victims'],
    labels=age_distribution['Age Group'],
    autopct='%1.1f%%',
    startangle=90
)

plt.title('Percentage Distribution of Shooting Victims by Age Group')
plt.tight_layout()
plt.show()

# Identify the most affected age group
most_affected_age = age_distribution.iloc[0]

print(f"Age group with the most victims: {most_affected_age['Age Group']}")
print(f"Number of victims: {most_affected_age['Number of Victims']}")
print(f"Percentage: {most_affected_age['Percentage']:.2f}%")

#############################################################################

# What percentage of incidents involve multiple victims?

# Count Victims per incident
victims_per_incident = (
    df_victims.groupby('INCIDENT_KEY')['VICTIM_ID'].count().reset_index(name='Number of Victims')
)

print(victims_per_incident.head())

# Identify incidents involving multiple victims
multiple_victim_incidents = victims_per_incident[
    victims_per_incident['Number of Victims'] > 1
]

print(multiple_victim_incidents.head())

# Calculate the percentage
total_incidents = len(victims_per_incident)

multiple_incidents = len(multiple_victim_incidents)

percentage = (multiple_incidents / total_incidents) * 100

print(f"Total incidents: {total_incidents}")
print(f"Incidents involving multiple victims: {multiple_incidents}")
print(f"Percentage of multiple-victim incidents: {percentage:.2f}%")

# Visualize the results
single_incidents = total_incidents - multiple_incidents

labels = ['Single Victim', 'Multiple Victims']
values = [single_incidents, multiple_incidents]

plt.figure(figsize=(8,8))

plt.pie(
    values,
    labels=labels,
    autopct='%1.1f%%',
    colors=['steelblue', 'coral'],
    startangle=90
)

plt.title('Percentage of NYC Shooting Incidents by Number of Victims')
plt.tight_layout()
plt.show()

###############################################################

# What percentage of incidents involve Fatals?
print(df_victims['STAT_MURDER_FLG'].value_counts(dropna=False))

# Identify incidents involving fatalities
fatal_incidents = df_victims[
    df_victims['STAT_MURDER_FLG'] == 'Y'
]['INCIDENT_KEY'].nunique()

total_incidents = df_victims['INCIDENT_KEY'].nunique()

# Calculate the percentage 
fatal_percentage = (fatal_incidents / total_incidents) * 100

print(f"Total incidents: {total_incidents}")
print(f"Incidents involving fatalities: {fatal_incidents}")
print(f"Percentage involving fatalities: {fatal_percentage:.2f}%")

# Visualize the results
import matplotlib.pyplot as plt

non_fatal_incidents = total_incidents - fatal_incidents

labels = ['Fatal Incidents', 'Non-Fatal Incidents']
values = [fatal_incidents, non_fatal_incidents]

plt.figure(figsize=(8, 8))

plt.pie(
    values,
    labels=labels,
    autopct='%1.1f%%',
    colors=['coral', 'steelblue'],
    startangle=90
)

plt.title('Percentage of NYC Shooting Incidents Involving Fatalities')
plt.tight_layout()
plt.show()

#############################################################################

# What is the distribution of perpitrator age?

# Check the age-group distribution

# Values to remove
values_to_drop = ['1020', '1028', '2021', '940', '224', '1822', 'UNKNOWN']

# Filter the DataFrame
df_offenders = df_offenders[
    ~df_offenders['PERP_AGE_GROUP'].isin(values_to_drop)
]

print(df_offenders['PERP_AGE_GROUP'].value_counts())

# Count prepetrators in each age group
age_distribution = df_offenders['PERP_AGE_GROUP'].value_counts()

print(age_distribution)

# Calculate percentage percentage
age_precentage = (
    df_offenders['PERP_AGE_GROUP'].value_counts(normalize=True) * 100
)

# Visualize age distribution
plt.figure(figsize=(10,6))

sns.countplot(
    data=df_offenders,
    x='PERP_AGE_GROUP',
    order=df_offenders['PERP_AGE_GROUP'].value_counts().index,
    color='steelblue'
)

plt.title('Distribution of Perpetrators by Age Group')
plt.xlabel('Perpetrator Age Group')
plt.xlabel('Number of Perpetrators')
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# Check missing values
print("Missing age groups:", df_offenders['PERP_AGE_GROUP'].isna().sum())

#############################################################################

# What percentage of race commit the shooting?

df_offenders = df_offenders[
    df_offenders['PERP_RACE'].str.upper() != 'UNKNOWN'
]

print(df_offenders['PERP_RACE'].value_counts())

# Calculate the percentage by race
race_percentage = (df_offenders['PERP_RACE'].value_counts(normalize=True) * 100)

print(race_percentage.round(2))

# Calculate frequency and percentage
race_distribution = df_offenders['PERP_RACE'].value_counts()

race_summary = pd.DataFrame({
    'Count': race_distribution,
    'Percentage': (df_offenders['PERP_RACE'].value_counts(normalize=True) * 100).round(2)
})

print(race_summary)

# Visualize the distribution

plt.figure(figsize=(10,6))

sns.barplot(
    x=race_percentage.index,
    y=race_percentage.values,
    color='steelblue'
)

plt.title('Percentage Distribution of Perpetrators by Race')
plt.xlabel('Perpetrator Race')
plt.ylabel('Percentage (%)')
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

################################################################################

# how many victims are associated with each shooting incident and how many offenders are recorded in each incident.

# Count the number of victims in each incident
victims_per_incident = (
    df_victims.groupby('INCIDENT_KEY')
    .size()
    .reset_index(name='TOTAL_VICTIMS')
)

print(victims_per_incident.head())

# Count the number of offenders in each incident
offenders_per_incident = (
    df_offenders.groupby('INCIDENT_KEY')
    .size()
    .reset_index(name='TOTAL_OFFENDERS')
)

print(offenders_per_incident.head())

# Count the shooting, offender and victim datasets

# Start with shooting data
df_incident_analysis = df_shootings.copy()

# Merge victim counts
df_incident_analysis = df_incident_analysis.merge(
    victims_per_incident,
    on='INCIDENT_KEY',
    how='left'
)

# Merge offender counts
df_incident_analysis = df_incident_analysis.merge(
    offenders_per_incident,
    on='INCIDENT_KEY',
    how='left'
)

# Replace missing counts with zero
df_incident_analysis[['TOTAL_VICTIMS', 'TOTAL_OFFENDERS']] = (
    df_incident_analysis[['TOTAL_VICTIMS', 'TOTAL_OFFENDERS']]
    .fillna(0)
    .astype(int)
)

print(df_incident_analysis.head())

# Analyze the number of victims per shooting
victim_distribution = (
    df_incident_analysis['TOTAL_VICTIMS']
    .value_counts()
    .sort_index()
)

print(victim_distribution)

# Visualize the number of victims per shooting
import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(10, 6))

sns.countplot(
    data=df_incident_analysis,
    x='TOTAL_VICTIMS',
    color='steelblue'
)

plt.title('Distribution of Victims per Shooting Incident')
plt.xlabel('Number of Victims')
plt.ylabel('Number of Shooting Incidents')

plt.tight_layout()
plt.show()

# Analyze offenders versus victims
offender_victim_analysis = (
    df_incident_analysis
    .groupby('TOTAL_OFFENDERS')
    .agg(
        TOTAL_INCIDENTS=('INCIDENT_KEY', 'count'),
        AVG_VICTIMS=('TOTAL_VICTIMS', 'mean'),
        MAX_VICTIMS=('TOTAL_VICTIMS', 'max')
    )
    .round(2)
    .reset_index()
)

print(offender_victim_analysis)

# Visualize the relationship
plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df_incident_analysis,
    x='TOTAL_OFFENDERS',
    y='TOTAL_VICTIMS',
    alpha=0.5
)

plt.title('Relationship Between Number of Offenders and Victims')
plt.xlabel('Number of Recorded Offenders')
plt.ylabel('Number of Victims')

plt.tight_layout()
plt.show()

# Identify incidents with the highest number of victims
top_incidents = (
    df_incident_analysis
    .sort_values('TOTAL_VICTIMS', ascending=False)
    [['INCIDENT_KEY', 'OCCUR_DATE', 'BORO',
      'TOTAL_OFFENDERS', 'TOTAL_VICTIMS']]
    .head(10)
)

print(top_incidents)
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
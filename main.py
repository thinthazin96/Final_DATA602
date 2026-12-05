import pandas as pd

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
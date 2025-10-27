import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data (set path as needed)
df = pd.read_csv('US_Accidents_Dec23_updated.csv')

# Quick data check
print(df.head())
print(df.columns)

# Convert Start_Time to datetime for time of day analysis
df['Start_Time'] = pd.to_datetime(df['Start_Time'])

# --- Visualization 1: Accidents by Hour ---
df['Hour'] = df['Start_Time'].dt.hour
plt.figure(figsize=(10,4))
sns.countplot(x='Hour', data=df)
plt.title('Accident Counts by Hour of Day')
plt.xlabel('Hour')
plt.ylabel('Number of Accidents')
plt.show()

# --- Visualization 2: Accidents by Weather Condition ---
top_weather = df['Weather_Condition'].value_counts().head(10)
plt.figure(figsize=(10,4))
sns.barplot(x=top_weather.index, y=top_weather.values)
plt.title('Accidents by Weather Condition (Top 10)')
plt.ylabel('Number of Accidents')
plt.xlabel('Weather Condition')
plt.xticks(rotation=30)
plt.show()

# --- Visualization 3: Accidents by Road Condition ---
if 'Road_Condition' in df.columns:
    top_road = df['Road_Condition'].value_counts().head(10)
    plt.figure(figsize=(8,4))
    sns.barplot(x=top_road.index, y=top_road.values)
    plt.title('Accidents by Road Condition (Top 10)')
    plt.ylabel('Number of Accidents')
    plt.xlabel('Road Condition')
    plt.xticks(rotation=30)
    plt.show()
else:
    print("Column 'Road_Condition' not found in dataset.")

# --- Visualization 4: Accident Hotspots Map (if Latitude/Longitude present) ---
if 'Start_Lat' in df.columns and 'Start_Lng' in df.columns:
    plt.figure(figsize=(8,6))
    plt.hexbin(df['Start_Lng'], df['Start_Lat'], gridsize=75, cmap='Reds', bins='log')
    plt.colorbar(label='log10(N accidents)')
    plt.title('Accident Hotspots in USA (Hexbin Map)')
    plt.xlabel('Longitude')
    plt.ylabel('Latitude')
    plt.show()

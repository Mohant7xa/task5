 Task 5 – Traffic Accident Data Analysis
 Prodigy InfoTech Internship
 Analyze accident patterns based on weather, road conditions, and time of day.

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


 1. Load Dataset

print("Loading dataset...")
df = pd.read_csv("US_Accidents_March23.csv")   # rename if your file name is different
print("Dataset Loaded Successfully!")
print(df.head())


 2. Basic Information

print("\n Dataset Info:")
print(df.info())

print("\n Missing Values:")
print(df.isnull().sum())


 3. Accidents by Weather Condition

print("\nPlotting accidents by weather...")

weather_counts = df['Weather_Condition'].value_counts().head(10)

plt.figure(figsize=(10,5))
sns.barplot(x=weather_counts.index, y=weather_counts.values)
plt.xticks(rotation=45)
plt.title("Top 10 Weather Conditions Causing Accidents")
plt.xlabel("Weather Condition")
plt.ylabel("Number of Accidents")
plt.tight_layout()
plt.show()


 4. Accidents by Road Condition

print("\nPlotting accidents by road conditions...")

road_conditions = df['Amenity'].value_counts().head(5)

plt.figure(figsize=(6,4))
sns.barplot(x=road_conditions.index, y=road_conditions.values)
plt.title("Accidents based on Presence of Amenities")
plt.xlabel("Amenity Present")
plt.ylabel("Accident Count")
plt.tight_layout()
plt.show()


 5. Accidents by Time of Day

print("\nPlotting accidents by time of day...")

df['Start_Time'] = pd.to_datetime(df['Start_Time'])
df['Hour'] = df['Start_Time'].dt.hour

plt.figure(figsize=(10,5))
sns.countplot(x='Hour', data=df)
plt.title("Accidents by Hour of Day")
plt.xlabel("Hour (0–23)")
plt.ylabel("Number of Accidents")
plt.tight_layout()
plt.show()


 6. Accident Hotspots (Top Cities)

print("\nPlotting top accident hotspot cities...")

top_cities = df['City'].value_counts().head(10)

plt.figure(figsize=(12,5))
sns.barplot(x=top_cities.index, y=top_cities.values)
plt.xticks(rotation=45)
plt.title("Top 10 Accident Hotspot Cities")
plt.xlabel("City")
plt.ylabel("Accident Count")
plt.tight_layout()
plt.show()

# ============================
# Completed
# ============================
print("\n✅ Task 5 Analysis Completed Successfully!")

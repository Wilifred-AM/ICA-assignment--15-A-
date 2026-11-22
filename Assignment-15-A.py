import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (9, 5)

df = pd.read_csv("ride_hailing_dataset.csv")

# Q1: Average fare by service type
print("Q1 - Average fare by service type:")
print(df.groupby("service_type")["fare"].mean().round(2), "\n")

# Q2: City with the most trips
print("Q2 - Trips by city:")
print(df["city"].value_counts(), "\n")

# Q3: Average distance per trip
print("Q3 - Average distance per trip (km):", round(df["distance_km"].mean(), 3), "\n")

# Q4: Trip ratings by gender
print("Q4 - Average trip rating by gender:")
print(df.groupby("gender")["trip_rating"].agg(["count", "mean"]).round(2), "\n")

# Q5: Bar chart of service type vs average fare
sns.barplot(data=df, x="service_type", y="fare", estimator="mean", errorbar=None)
plt.title("Average fare by service type")
plt.xlabel("Service type")
plt.ylabel("Average fare (PKR)")
plt.tight_layout()
plt.show()
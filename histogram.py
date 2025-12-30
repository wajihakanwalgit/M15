import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("Penguins Data.csv")


features = [
    "Culmen Length (mm)",
    "Culmen Depth (mm)",
    "Flipper Length (mm)",
    "Body Mass (g)"
]
df = df[features].dropna()


plt.figure()
plt.hist(df["Culmen Length (mm)"], bins=15, range=(30, 60), color="skyblue")
plt.title("Histogram of Culmen Length (mm)")
plt.xlabel("Culmen Length (mm)")
plt.ylabel("Frequency")
plt.show()


plt.figure()
plt.hist(df["Culmen Depth (mm)"], bins=15, range=(13, 22), color="lightgreen")
plt.title("Histogram of Culmen Depth (mm)")
plt.xlabel("Culmen Depth (mm)")
plt.ylabel("Frequency")
plt.show()


plt.figure()
plt.hist(df["Flipper Length (mm)"], bins=15, range=(170, 235), color="orange")
plt.title("Histogram of Flipper Length (mm)")
plt.xlabel("Flipper Length (mm)")
plt.ylabel("Frequency")
plt.show()


plt.figure()
plt.hist(df["Body Mass (g)"], bins=15, range=(2700, 6300), color="salmon")
plt.title("Histogram of Body Mass (g)")
plt.xlabel("Body Mass (g)")
plt.ylabel("Frequency")
plt.show()

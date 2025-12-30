import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv("Penguins Data.csv")

features = [
    "Culmen Length (mm)",
    "Culmen Depth (mm)",
    "Flipper Length (mm)",
    "Body Mass (g)"
]
df = df[features].dropna()


plt.figure()
plt.scatter(df["Culmen Length (mm)"], df["Body Mass (g)"])
plt.xlabel("Culmen Length (mm)")
plt.ylabel("Body Mass (g)")
plt.title("Culmen Length vs Body Mass")
plt.show()


plt.figure()
plt.scatter(df["Culmen Depth (mm)"], df["Body Mass (g)"])
plt.xlabel("Culmen Depth (mm)")
plt.ylabel("Body Mass (g)")
plt.title("Culmen Depth vs Body Mass")
plt.show()


sns.pairplot(df)
plt.show()


df_sorted = df.sort_values("Culmen Length (mm)")

plt.figure()
plt.fill_between(
    df_sorted["Culmen Length (mm)"],
    df_sorted["Body Mass (g)"],
    alpha=0.7
)
plt.xlabel("Culmen Length (mm)")
plt.ylabel("Body Mass (g)")
plt.title("Area Graph: Culmen Length vs Body Mass")
plt.show()

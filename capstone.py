import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Penguins Data.csv")

print(df.isnull().sum())

plt.figure(figsize=(10, 5))
sns.heatmap(df.isnull(), cbar=False)
plt.show()

num_cols = df.select_dtypes(include=["float64", "int64"]).columns
cat_cols = df.select_dtypes(include=["object"]).columns

for col in num_cols:
    df[col].fillna(df[col].mean(), inplace=True)

for col in cat_cols:
    df[col].fillna(df[col].mode()[0], inplace=True)

sns.pairplot(df[num_cols])
plt.show()

plt.figure(figsize=(8, 6))
sns.heatmap(df[num_cols].corr(), annot=True, cmap="coolwarm")
plt.show()

plt.figure(figsize=(10, 6))
sns.boxplot(data=df[num_cols])
plt.xticks(rotation=45)
plt.show()

plt.figure()
sns.countplot(x="Gender", data=df)
plt.show()

plt.figure()

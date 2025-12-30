import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

july_data = {
    "Day": [1, 2, 3, 4, 5, 6, 7],
    "Birth_Rate": [120, 125, 123, 130, 128, 135, 140]
}

df_july = pd.DataFrame(july_data)

plt.figure()
plt.bar(df_july["Day"], df_july["Birth_Rate"], color='skyblue', width=0.6, edgecolor='black')
plt.title("July Birth Rate")
plt.xlabel("Day")
plt.ylabel("Birth Rate")
plt.show()

august_data = {
    "Day": [1, 2, 3, 4, 5, 6, 7],
    "Birth_Rate": [118, 122, 121, 127, 129, 133, 138]
}

df_august = pd.DataFrame(august_data)

plt.figure()
plt.bar(df_august["Day"], df_august["Birth_Rate"], color='orange', width=0.6, edgecolor='black')
plt.title("August Birth Rate")
plt.xlabel("Day")
plt.ylabel("Birth Rate")
plt.show()

x = np.arange(len(df_july["Day"]))

plt.figure()
plt.bar(x - 0.2, df_july["Birth_Rate"], width=0.4, color='skyblue', edgecolor='black', label='July')
plt.bar(x + 0.2, df_august["Birth_Rate"], width=0.4, color='orange', edgecolor='black', label='August')
plt.xticks(x, df_july["Day"])
plt.title("Birth Rate Comparison (July vs August)")
plt.xlabel("Day")
plt.ylabel("Birth Rate")
plt.legend()
plt.show()

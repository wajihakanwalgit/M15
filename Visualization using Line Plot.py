import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

july_data = {
    "Day": [1, 2, 3, 4, 5, 6, 7],
    "Birth_Rate": [120, 125, 123, 130, 128, 135, 140]
}

df_july = pd.DataFrame(july_data)

plt.figure()
plt.plot(df_july["Day"], df_july["Birth_Rate"], marker='o', linestyle='--', linewidth=2, color='blue')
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
plt.plot(df_august["Day"], df_august["Birth_Rate"], marker='s', linestyle='-.', linewidth=2, color='green')
plt.title("August Birth Rate")
plt.xlabel("Day")
plt.ylabel("Birth Rate")
plt.show()

plt.figure()
plt.plot(df_july["Day"], df_july["Birth_Rate"], marker='o', linestyle='--', linewidth=2, color='blue', label='July')
plt.plot(df_august["Day"], df_august["Birth_Rate"], marker='s', linestyle='-.', linewidth=2, color='green', label='August')
plt.title("Birth Rate Comparison (July vs August)")
plt.xlabel("Day")
plt.ylabel("Birth Rate")
plt.legend()
plt.show()

x = np.arange(1, 11)
y = 6*x**2 + x + 1

plt.figure()
plt.plot(x, y, marker='d', linestyle='-', linewidth=2, color='red')
plt.title("y = 6x² + x + 1")
plt.xlabel("x")
plt.ylabel("y")
plt.show()

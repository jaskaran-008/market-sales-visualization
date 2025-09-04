import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("reliance_mart_sales.csv")

plt.plot(data["Price"].head())
plt.xlabel("Index")
plt.ylabel("Price")


plt.show()


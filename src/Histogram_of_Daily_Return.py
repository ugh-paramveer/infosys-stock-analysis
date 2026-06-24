import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("data/infosys_processed.csv")

yesterday=df["Close"].shift(1)
today=df["Close"]
returns=((today-yesterday)/yesterday)*100
df["daily_returns"]=returns
best_return=df["daily_returns"].max()
worst_return=df["daily_returns"].min()

plt.hist(df["daily_returns"],color="#FF69B4")
plt.savefig("images/returns_histogram.png")
plt.show()
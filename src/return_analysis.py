import pandas as pd

df=pd.read_csv("data/infosys.csv")

yesterday=df["Close"].shift(1)
today=df["Close"]
returns=((today-yesterday)/yesterday)*100
df["daily_returns"]=returns
best_return=df["daily_returns"].max()
worst_return=df["daily_returns"].min()
print(df[df["daily_returns"]==best_return])
print(df[df["daily_returns"]==worst_return])

df.to_csv("data/infosys_processed.csv",index=False)
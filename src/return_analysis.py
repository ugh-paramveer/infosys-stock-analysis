import pandas as pd

df=pd.read_csv("data/infosys.csv")

yesterday=df["Close"].shift(1)
today=df["Close"]
returns=((today-yesterday)/yesterday)*100
df["daily_returns"]=returns
print(df["daily_returns"].describe())
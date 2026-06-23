import pandas as pd

df=pd.read_csv("data/infosys.csv")

new=df["Close"][2]
old=df["Close"][1]
returns=(new-old)/old
print(returns*100)

import pandas as pd

df=pd.read_csv("data/infosys.csv")

# print(df.head())
# print(df.info())
# print(df.isnull().sum())
# print(df.describe())
# print(df.duplicated().sum())
df["Date"] = pd.to_datetime(df["Date"])

# print(df["Date"].min())
# print(df["Date"].max())
# print(df["Date"].count())
new=df["Close"][2]
old=df["Close"][1]
returns=(new-old)/old
print(returns.round(2))
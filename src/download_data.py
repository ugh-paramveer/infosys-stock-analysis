import yfinance as yf

data = yf.download(
    "INFY.NS",
    start="2025-01-01",
    end="2026-01-01"
)

data.columns = data.columns.droplevel(1)
data.reset_index(inplace=True)

data.to_csv("data/infosys.csv",index=False)
print(data.head())
print(data.columns)

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates



df=pd.read_csv("data/infosys.csv")

#Date vs Close
df["Date"]=pd.to_datetime(df["Date"])
plt.figure(figsize=(12,6))
# Rotate the labels and align their right edges to the ticks
plt.xticks(rotation=45)
plt.plot(df["Date"],df["Close"],color="blue",label="Infosys Close Price")
plt.gca().xaxis.set_major_locator(mdates.MonthLocator())
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%b"))
plt.legend()
plt.xlabel("date")
plt.ylabel("close")
plt.title("line chart")
plt.savefig("images/line_chart.png")

plt.show()
# range refers to  the difference between the highest and lowest prices of a 
# security over a specific period, such as a day, month, or year.

#like if high=1485,low=1440 range = 45 meaning movement was around 45 

import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("data/infosys_processed.csv")
df["daily_range"]=df["High"]-df["Low"]

max_range=df["daily_range"].max()
min_range=df["daily_range"].min()
print(max_range)
print(min_range)

print(df[ df["daily_range"]==max_range])
print(df[df["daily_range"]==min_range])

plt.hist(df["daily_range"],color="orange")
plt.savefig("images/daily_range_histogram.png")
plt.show()

df.to_csv("data/infosys_processed.csv",index=False)


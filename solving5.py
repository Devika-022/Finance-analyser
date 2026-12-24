import pandas as pd 

df = pd.read_csv("transactions.csv")
df["date"] = pd.to_datetime(df["date"])

#1.top 3 merchants by total spending 
top3 = df.groupby("merchant")["amount"].sum().sort_values(ascending=False).head(3)
print(top3)

#2. number of transactions per merchants 
counts = df.groupby("merchant")["amount"].count()
print(counts)

#3. total spent after 2026-12-08
after = df[df["date"] > "2026-12-08"]
print(after["amount"].sum())
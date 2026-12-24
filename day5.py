import pandas as pd

df = pd.read_csv("transactions.csv")

print(df)
print(df.shape)
print(df.columns)
print(df.dtypes)

print(df["amount"])
print(df["amount"].sum())
print(df["amount"].max())
print(df["amount"].mean())

#big = df[df["amount"] < 500]
#print(big)

Swiggy = df[df["merchant"] == "Swiggy"]
print(Swiggy)

print(df["merchant"].unique()) #unique() lists each different value once.

by_merchant = df.groupby("merchant")["amount"].sum()
print(by_merchant)

print(by_merchant.sort_values(ascending=False))
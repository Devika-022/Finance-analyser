import pandas as pd

df = pd.read_csv("statement_nov_dec.csv")
df["date"]=pd.to_datetime(df["date"])

print(df.dtypes)

df["month"]=df["date"].dt.to_period("M")
df["week"] = df["date"].dt.to_period("W")
df["weekday"] = df["date"].dt.day_name()

#print(df)

monthly = df.groupby("month")["amount"].sum()
print(monthly)

print(monthly.pct_change() * 100) #comparing the 2 months

weekly = df.groupby("week")["amount"].sum()
print(weekly)

print(weekly.iloc[-1], "this week")
print(weekly.iloc[-2], "last week")


"""
1. Total spent per category per month. Use your get_category 
function with .apply, then group by two columns 
at once: df.groupby(["month", "category"])["amount"].sum().
2. Which weekday has the highest total spending?
3. Which single week had the highest spending, and how much was it?
"""

#df["weekday"]=df["date"].dt.day_name()
print(df.groupby("weekday")["amount"].sum().sort_values(ascending=False))


#df["week"] = df["date"].dt.to_period("W")
print(df.groupby("week")["amount"].sum().idxmax().max())
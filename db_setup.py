import sqlite3
import pandas as pd

df = pd.read_csv("transactions.csv")
conn = sqlite3.connect("finance.db")
df.to_sql("transactions", conn, if_exists="replace", index=False)
conn.close()
print("Saved", len(df), "rows")



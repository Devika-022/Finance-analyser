
import sqlite3
import pandas as pd

conn = sqlite3.connect("finance.db")

# How many times did I pay each merchant?
query = """
SELECT merchant , COUNT(*) AS times
FROM transactions
GROUP BY  merchant
"""
print(pd.read_sql(query,conn))


# 1.Merchant and amount for bills below 200, smallest first
query = """
SELECT merchant, amount
FROM  transactions
WHERE amount < 200
ORDER BY amount ASC
"""
print(pd.read_sql(query,conn))

#Bills between 200 and 500
query = """
SELECT merchant, amount
FROM transactions
Where amount >= 200 AND amount <=500
ORDER BY amount ASC
"""
print(pd.read_sql(query,conn))

#Top 3 merchants by total spending
query = """
SELECT merchant, SUM(amount) AS total
FROM transactions
GROUP BY merchant
ORDER BY total DESC
Limit 3
"""
print(pd.read_sql(query,conn))

#Total per merchant, only bills above 200
query = """
SELECT merchant,SUM(amount) AS total
FROM transactions
WHERE amount > 200
GROUP BY merchant
ORDER BY total ASC
"""
print(pd.read_sql(query,conn))

#Challenge: the merchant you paid most often
query = """
SELECT merchant, COUNT(*) AS times
FROM transactions
GROUP BY merchant
ORDER BY times DESC
LIMIT 1
"""
print(pd.read_sql(query, conn))
conn.close()


def get_category(merchant):
    merchant = merchant.lower()
    if "swiggy" in merchant or "zomoto" in merchant:
        return "food"
    elif "irctc" in merchant or "uber" in merchant:
        return "travel"
    elif "amazon" in merchant:
        return "shopping"
    else:
        return "others"

totals = {}

import csv

with open("statement.csv") as  file:
    reader = csv.DictReader(file)
    for row in reader:
       try:
           amount = int(row["amount"])
       except ValueError:
           print("Skipping bad row:", row["merchant"])
           continue
           
       category = get_category (row["merchant"])
       amount = int (row["amount"])
       if category in totals:
           totals[category] = totals[category] + amount
       else:
           totals[category] = amount 

print(totals)              

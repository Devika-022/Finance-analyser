"""
def add_gst(price):
    total = price + price * 0.18
    return total

print(add_gst(100))
print(add_gst(500))

def get_category(merchant):
    merchant = merchant.lower()
    if "swiggy" in merchant  or "zomato" in merchant:
        return  "food"
    elif "irctc" in merchant or "uber" in merchant:
        return "transport"
    elif "amazon" in merchant or "flipcart" in merchant:
        return "shopping"
    else:
        return "other"

print(get_category("swiggy order"))
print(get_category("uber ride"))
print(get_category("shopping done"))    

"""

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
       category = get_category (row["merchant"])
       amount = int (row["amount"])
       if category in totals:
           totals[category] = totals[category] + amount
       else:
           totals[category] = amount 

print(totals)              





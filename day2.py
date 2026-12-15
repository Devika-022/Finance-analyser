#Lists and loops

expenses = [347, 260, 1067, 2000, 1300]

expenses.append(260)
print(expenses)
print(sum(expenses))
print(max(expenses))
print(min(expenses))

#for amount in expenses:
 #   print("spent:", amount)
#Loops repeating work
for amount in expenses:
    if amount > 500:
     print("big expenses:", amount)

total = 0
for amount in expenses:
   total = total + amount
print("Total:", total)           

 #Dictionaries

transactions1 = {
   "date": "2026-12-01",
   "merchant": "swiggy",
   "amount": 350,
   "category":"food"
 }
print(transactions1["merchant"])
print(transactions1["amount"])

transactions2 = [
    {"merchant": "Swiggy", "amount": 349, "category": "Food"},
    {"merchant": "IRCTC", "amount": 1250, "category": "Travel"},
    {"merchant": "Zomato", "amount": 280, "category": "Food"},
    {"merchant": "Amazon", "amount": 899, "category": "Shopping"},
]

#for t in transactions2:
 #   print(t["merchant"], "-", t["amount"])

totals  = {}

for t in transactions2:
   category = t["category"]
   if category in totals:
      totals[category] = totals[category] + t["amount"]
   else:
      totals[category] = t["amount"]

print(totals)         


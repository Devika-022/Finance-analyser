name = input("what is your name? ")
salary = int(input("Monthly income: "))
rent = int(input("Monthly rent: "))
food = int(input("Monthly food spending: "))

total_spent =rent + food
savings = salary - total_spent

print (f"hi{name}! you spent is{total_spent} and  saved is {savings}.")  

if savings < 0 :
    print("warning: your overspending")
else:
    print("Nice, you are saving money")    

try:
    number = int ("500")
    print("converted:" , number)
except ValueError:
    print("That was not a valid number")

print("Program continues")       

class transaction:
    def __init__(self, merchant, amount):
        self.merchant = merchant
        self.amount = amount
        self.describe = "amazon spents 899"

    def is_big(self):
        return self.amount > 500

t1 = transaction ("amazon", 899)
t2 = transaction ("swiggy", 349)

print(t1.merchant)
print(t1.describe())
print(t2.describe())
print(t1.is_big())
print(t2.is_big())
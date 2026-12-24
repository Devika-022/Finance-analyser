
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







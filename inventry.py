# Custom Exception Framework (Inventory System)
class OutOfStockError(Exception):
    pass

class InvalidProductIDError(Exception):
    pass

inventory = {"P101": 10, "P102": 0}

try:
    pid = input("Enter product ID: ")
    qty = int(input("Enter quantity: "))

    if pid not in inventory:
        raise InvalidProductIDError("Invalid Product ID")

    if inventory[pid] == 0:
        raise OutOfStockError("Product out of stock")

    inventory[pid] -= qty
    print("Product purchased")

except InvalidProductIDError as e:
    print(e)

except OutOfStockError as e:
    print(e)
# E-comerce order management :
stock = {"Laptop": 5, "Phone": 10}

try:
    product = input("Enter product: ")
    quantity = int(input("Enter quantity: "))
    coupon = input("Enter coupon code: ")

    if product not in stock:
        raise Exception("Product not available")

    if stock[product] < quantity:
        raise Exception("Out of stock")

    if coupon != "SAVE10":
        raise Exception("Invalid coupon code")

    payment = input("Payment method: ")

    if payment not in ["UPI", "Card", "Cash"]:
        raise Exception("Invalid payment method")

    stock[product] -= quantity
    print("Order placed successfully")

except ValueError:
    print("Invalid quantity")

except Exception as e:
    print(e)
# Banking System With Transactions :
class OverdraftError(Exception):
    pass

accounts = {"A101": 5000, "A102": 3000}

try:
    sender = input("Sender account: ")
    receiver = input("Receiver account: ")
    amount = int(input("Enter amount: "))

    if sender not in accounts or receiver not in accounts:
        raise Exception("Invalid account number")

    if accounts[sender] < amount:
        raise OverdraftError("Insufficient balance")

    accounts[sender] -= amount
    accounts[receiver] += amount

    print("Transaction successful")

except OverdraftError as e:
    print(e)

except ValueError:
    print("Invalid amount")

except Exception as e:
    print(e)
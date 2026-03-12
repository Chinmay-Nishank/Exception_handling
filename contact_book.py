contacts = {}

try:
    name = input("Enter name: ")
    phone = input("Enter phone number: ")

    if name == "" or phone == "":
        raise Exception("Fields cannot be empty")

    if not phone.isdigit():
        raise Exception("Invalid phone number")

    if name in contacts:
        raise Exception("Duplicate contact")

    contacts[name] = phone

    search = input("Search contact name: ")

    print("Phone:", contacts[search])

except KeyError:
    print("Contact not found")

except Exception as e:
    print(e)
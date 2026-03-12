# Flight Booking System
class SeatNotAvailable(Exception):
    pass

seats = 5

try:
    name = input("Passenger name: ")
    seats_required = int(input("Seats required: "))

    if name == "":
        raise Exception("Invalid passenger details")

    if seats_required > seats:
        raise SeatNotAvailable("Seats not available")

    payment = input("Payment status (success/fail): ")

    if payment == "fail":
        raise Exception("Payment failed")

    seats -= seats_required

    print("Flight booked successfully")

except SeatNotAvailable as e:
    print(e)

except ValueError:
    print("Invalid seat number")

except Exception as e:
    print(e)
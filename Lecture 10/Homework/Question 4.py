cost = 5

try:
    tickets = int(input("How many tickets do you want?"))
except ValueError:
    print("Please enter a number")
else:
    print(f"Total: £{cost*tickets}")
finally:
    print("Thank you for visiting")

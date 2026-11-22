menu = ["Chicken", "Burger", "Noodles", "Fish"]
try:
    position = int(input("What is the position of the dish you want?"))
    print(f"You ordered {menu[position]}")
except (IndexError,ValueError):
    print("Invalid choice")
except Exception:
    print("Something went wrong")
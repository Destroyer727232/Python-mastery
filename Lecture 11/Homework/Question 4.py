class Pizza:
    def __init__(self,size):
        self.size = size

    def __eq__(self,other):
        if self.size == other.size:
            return True
        else:
            return False

    def __lt__(self,other):
        if self.size < other.size:
            return True
        else:
            return False

    def __gt__(self,other):
        if self.size > other.size:
            return True
        else:
            return False

pizza1 = Pizza(9)
pizza2 = Pizza(12)

print(pizza1 == pizza2)
print(pizza1 < pizza2)
print(pizza1 > pizza2)

if pizza1 == pizza2:
    print("Both pizzas are the same size")
elif pizza1 > pizza2:
    print(f"Larger pizza: {pizza1.size}")
elif pizza1 < pizza2:
    print(f"Larger pizza: {pizza2.size}")
     

class Product:
    def __init__(self,id,name,price,quantity):
        self.id = id
        self.name =name
        self.price = price
        self.quantity = quantity

class ShoppingCart:
    def __init__(self,items):
        self.items = items

    def get_total_value(self):
        total_value = 0
        for item in self.items:
            self.total_value = self.total_value + item.price*item.quantity
        return total_value
        
    def add_product(self,Product):
        self.items.append(Product)

    def __add__(self, other):
        return self.items[self.items + other]

    def __sub__(self, id):
        return self.items.remove(Product(id))

    def __eq__(self,other):
        if self.get_total_value() == other.get_total_value():
            return True
        else:
            return False

    def __gt__(self,other):
        if self.total_value > other.total_value:
            return True
        else:
            return False

    def __len__(self):
        return len(self.items)

    def __str__(self):
        print(f"""
        =====Shopping cart=====

        1. {self.items[0][self.name]} - {self.items}
        
        
        """)
        
    
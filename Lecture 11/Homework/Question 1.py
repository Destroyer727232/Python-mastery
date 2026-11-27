class Vehicle:
    def __init__(self,brand,year):
        self.brand = brand
        self.year = year

    def details(self):
        print(f"Brand: {self.brand}")
        print(f"Year: {self.year}")

class Car(Vehicle):
    def __init__(self,brand,year,doors):
        super().__init__(brand,year)
        self.doors = doors

    def full_details(self):
        self.details()
        print("Type: Car")
        print(f"Doors: {self.doors}")

class Bike(Vehicle):
    def __init__(self,brand,year,style):
        super().__init__(brand,year)
        self.style = style

    def full_details(self):
            self.details()
            print("Type: Bike")
            print(f"Bike style: {self.style}")

vehicle1 = Car("Mercedes-benz",2024,4)
vehicle1.full_details()
vehicle2 = Bike("Apollo",2026,"mountain")
vehicle2.full_details()


    
class Vehicle:
    def __init__(self,brand,model,rental_price):
        self.brand = brand
        self.model = model
        self.rental_price = rental_price

    def display_vehicle(self):
        print(f"Vehicle brand: {self.brand}")
        print(f"Vehicle model: {self.model}")
        print(f"Vehicle rental price: {self.rental_price}")

class RentalVehicle(Vehicle):
    def __init__(self,brand,model,rental_price,vehicle_number):
        super().__init__(brand,model,rental_price)
        self.vehicle_number = vehicle_number
        self.is_available = True

    def rent_vehicle(self):
        self.is_available = False
        print("Vehicle successfully rented!")

class CustomerRental(RentalVehicle):
    def __init__(self,brand,model,rental_price,vehicle_number,customer_name,rental_days):
        super().__init__(brand,model,rental_price,vehicle_number)
        self.customer_name = customer_name
        if rental_days < 1:
            raise ValueError(f"Rental days must be more than 0. Value given: {rental_days} ")

        elif type(rental_days) == str:
            raise ValueError(f"Rental days must be an integer value. Value given: {type(rental_days)} ")

        else:
            self.rental_days = rental_days

    def calculate_bill(self):
        print(f"Total rental cost: {self.rental_price*self.rental_days}")

    def display_details(self):
        print(f"Customer name: {self.customer_name}")
        Vehicle.display_vehicle

    def return_vehicle(self):
        self.is_available = True
        print(f"Vehice returned succefully!")


        

class Cooker:
    def __init__(self,robot_name,price):
        self.robot_name = robot_name
        self.price = price

    def cook_dish(self,dish):
        print(f"Cooking {dish}")

class Cleaner:
    def __init__(self,robot_name,price):
        self.robot_name = robot_name
        self.price = price

    def clean_room(self,room):
        print(f"Cleaning the {room}")

class HouseRobot(Cooker,Cleaner):
    def __init__(self,robot_name,price):
        Cooker.__init__(self,robot_name,price)
        Cleaner.__init__(self,robot_name,price)

robot1 = HouseRobot("Pybot",2000)
print(f"{robot1.robot_name} costs {robot1.price}")
robot1.cook_dish("Chicken")
robot1.clean_room("Bedroom")


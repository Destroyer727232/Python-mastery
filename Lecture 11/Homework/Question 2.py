class Character:
    def __init__(self,name,health):
        self.name = name
        self.health = health

    def describe(self):
        print(f"Name: {self.name}")
        print(f"Health: {self.health}")

class Warrior(Character):
    def __init__(self,name,health,strength):
        super().__init__(name,health)
        self.strength = strength

    def describeV2(self):
        self.describe()
        print(f"Strength: {self.strength}")

class Mage(Character):
    def __init__(self,name,health,mana):
        super().__init__(name,health)
        self.mana = mana

    def describeV2(self):
        self.describe()
        print(f"Mana: {self.mana}")

class Paladin(Warrior):
    def __init__(self,name,health,strength,shield):
            super().__init__(name,health,strength)
            self.shield = shield

    def describeV3(self):
        self.describeV2()
        print(f"Shield: {self.shield}")    


paladin1 = Paladin("Hemanth",200,20,50)
paladin1.describeV3()
print(f"Class chain: {[cls.__name__ for cls in Paladin.__mro__][0]} -> {[cls.__name__ for cls in Paladin.__mro__][1]} -> {[cls.__name__ for cls in Paladin.__mro__][2]}")
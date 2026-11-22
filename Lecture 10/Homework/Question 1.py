class Athlete:
    def __init__(self,name):
        self.name = name

class Runner(Athlete):
    def __init__(self,name,speed):
        super().__init__(name)
        self.speed = speed

class MarathonRunner(Runner):
    def __init__(self,name,speed,distance):
        super().__init__(name,speed)
        self.distance = distance

    def race_time(self):
        return self.distance / self.speed
    
marathonrunner1 = MarathonRunner("Hemanth",15,45)
print(f"{marathonrunner1.name} runs {marathonrunner1.distance} at {marathonrunner1.speed} and needs {marathonrunner1.race_time()} hours.")
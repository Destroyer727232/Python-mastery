class Time:
    def __init__(self,hours,minutes):
        self.hours = hours
        self.minutes = minutes

    def __add__(self,other):
        self.total_hours = self.hours + other.hours
        self.total_minutes = self.minutes + other.minutes
        while self.total_minutes > 59:
            if self.total_minutes >= 60:
                self.total_minutes = self.total_minutes - 60
                self.total_hours = self.total_hours + 1
            else:
                break

        return Time(self.total_hours,self.total_minutes)

    def __str__(self):
        return (f"{self.hours} hours {self.minutes} minutes")

time1 = Time(1,25)
time2 = Time(2,55)
print(time1 + time2)
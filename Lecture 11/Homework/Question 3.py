class Time:
    def __init__(self,hours,minutes):
        self.hours = hours
        self.minutes = minutes

    def __add__(self,other):
        self.total_hours = self.hours + self.hours
        self.total_minutes = self.minutes + self.minutes
        while self.total_minutes > 59:
            if self.total_minutes >= 60:
                self.total_minutes = self.total_minutes - 60
                self.total_hours = self.total_hours + 1

        return Time(self.total_hours, self.total_minutes)

time1 = Time(1,30)
time2 = Time(2,45)
print(time1 + time2)
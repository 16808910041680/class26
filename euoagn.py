class bus ():
    def __init__ (self, type, miles, passengers):
        self.type = type
        self.miles = miles
        self.passengers = passengers
class schoolbus (bus):
    pass
School_bus = schoolbus("schoolbus", 40, 15)
print ("Bus type:", School_bus.type, 
       "Miles per gallon:", School_bus.miles,
       "Passengers:", School_bus.passengers)

class citybus (bus):
        pass
city_bus = citybus("citybus", 50, 100)
print ("Bus type:", city_bus.type, 
       "Miles per gallon:", city_bus.miles,
       "Passengers:", city_bus.passengers)
        
class bird(object):
    def __init__ (self):
        print ("Bird is ready")
    def Item (self):
        return "Bird is an animal"
    def fly (self):
        return "Bird can fly"

class penguin(bird):
    def __init__ (self):
        super().__init__()
        print ("Penguin is ready")
    def Item (self):
        return "Penguin is a bird"
    def fly (self):
        return "Penguin cannot fly"
    def swim (self):
        return "Penguin can swim"
peggy = penguin()
print(peggy.Item())
print(peggy.fly())
print(peggy.swim())
print(bird().Item())
print(bird().fly())


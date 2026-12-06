class Driver:

    def __init__(self, name, rating):
        self.name = name
        self.rating = rating
        self.is_available = True
    
    def acceptRide():
        pass

    def completeRide():
        pass
    
    def __str__(self):
        return f"Name:{self.name}, Rating:{str(self.rating)}"


driver_one = Driver("Ramesh", 4.8)
print(driver_one)
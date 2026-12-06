class Rider:

    def __init__(self, name):
        self.name = name


    def book_ride(self):
        pass

    def cancel_ride(self):
        pass

    def __repr__(self):
        return f"Name:{self.name}"


rider_one = Rider("John")
print(repr(rider_one))

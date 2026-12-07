
class Car:

    def __init__(self, make, model, trips):
        lst = trips.copy()
        self.make = make
        #civic.make = "Honda"
        self.model = model
        #civic.model = "Civic"
        if self.make:
            c += 1
        if self.model:
            c += 1
        self.data = c
        self.year = 0

    def add_year(self, year):
        self.year = year

    def __str__(self):
        return f"Car({self.make}, {self.model})"

if __name__ == "__main__":
    civic = Car("Honda", "Civic")
    camry = Car("Toyota", "Camry")
    civic.year = 2026
    camry.add_year(2026)
    print(civic)
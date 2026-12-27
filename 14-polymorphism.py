class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def get_description(self):
        return f"{self.year} {self.make} {self.model}"

    def start_engine(self):
        return "The engine is starting."

    def stop_engine(self):
        return "The engine is stopping."

class ElectricCar(Car):
    def __init__(self, make, model, year, battery_capacity):
        super().__init__(make, model, year)
        self.battery_capacity = battery_capacity

    def get_description(self):
        return f"{self.year} {self.make} {self.model} (Electric Car)"

    def start_engine(self):
        return "The electric engine is starting silently."

    def stop_engine(self):
        return "The electric engine is stopping silently."


electric_car = ElectricCar("Tesla", "Model S", 2022, 100)
print(electric_car.get_description())
print(electric_car.start_engine())

car = Car("Toyota", "Camry", 2021)
print(car.get_description())




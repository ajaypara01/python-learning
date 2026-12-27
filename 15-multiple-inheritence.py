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

class HybridCar(Car):
    def __init__(self, make, model, year, battery_capacity, fuel_capacity):
        super().__init__(make, model, year)
        self.battery_capacity = battery_capacity
        self.fuel_capacity = fuel_capacity

    def get_description(self):
        return f"{self.year} {self.make} {self.model} (Hybrid Car)"

    def start_engine(self):
        return "The hybrid engine is starting."

    def stop_engine(self):
        return "The hybrid engine is stopping."

class SportsCar(ElectricCar):
    def __init__(self, make, model, year, battery_capacity, top_speed):
        super().__init__(make, model, year, battery_capacity)
        self.top_speed = top_speed

    def get_description(self):
        return f"{self.year} {self.make} {self.model} (Sports Car)"

    def start_engine(self):
        return "The sports car engine is roaring to life!"

    def stop_engine(self):
        return "The sports car engine is shutting down."

sports_car = SportsCar("Porsche", "911 Turbo", 2023, 20, 200)
isObject = isinstance(sports_car, Car)
print(isObject)
print(sports_car.get_description())
print(sports_car.start_engine())
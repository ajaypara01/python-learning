class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def display_info(self):
        return f"Maker: {self.make}, Model: {self.model}"


class ElectricCar(Car):
    def __init__(self, make, model, battery_capacity):
        super().__init__(make, model)
        self.battery_capacity = battery_capacity
    
    def display_info(self):
        return f"Maker: {self.make}, Model: {self.model}, Battery Capacity: {self.battery_capacity} kWh"

car  = Car("Toyota", "Camry")
car2 = Car("Honda", "Civic")
electric_car = ElectricCar("Tesla", "Model S", 100)

print(car.display_info())
print(car2.display_info())
print(electric_car.display_info())
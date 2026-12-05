# Problem: Create an ElectricCar class that inherits from the Car class and has an additional attribute battery_size.


class Car:
    def __init__(self, brand, model):
        self.model = model
        self.brand = brand

    def full_name(self):
        return f"{self.brand} {self.model}"


class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size


new_car = ElectricCar("Tesla", "Model S","9000w")

print(new_car.brand)
print(new_car.model)
print(new_car.battery_size)
print(new_car.full_name())


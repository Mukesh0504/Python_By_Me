# Problem: Modify the Car class to encapsulate the brand attribute, making it private, and provide a getter method for it.


class Car:
    def __init__(self, brand, model):
        self.__brand = brand
        self.model = model

    def display_name(self):
        return f"{self.__brand} {self.model}"

    def get_brand(self):
        return self.__brand


class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size


new_car = Car("Maruti", "Suzuki")
# print(new_car.__brand)
print(new_car.display_name())


elec_car = ElectricCar("Tesla", "Model S", "9000kwh")

# print(elec_car.__brand)
print(elec_car.model)
print(elec_car.battery_size)
print(elec_car.display_name())
print(elec_car.get_brand())

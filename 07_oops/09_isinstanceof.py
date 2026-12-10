# Problem: Demonstrate the use of isinstance() to check if my_tesla is an instance of Car and ElectricCar.


class Car:
    total_car = 0

    def __init__(self, brand, model):
        self.__brand = brand
        self.__model = model
        Car.total_car += 1

    def display_name(self):
        return f"{self.__brand} {self.__model}"

    def get_brand(self):
        return self.__brand

    def fuel_type(self):
        return "Petrol or Diesel"

    @staticmethod
    def general_description():
        return "Cars are means of transport"

    @property  # it create the function as a property so we can call it by name only
    def model(self):
        return self.__model


class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size

    def fuel_type(self):
        return "Electric charge"


new_car = Car("Maruti", "Suzuki")
tesla_car = ElectricCar("Tesla", "Model S", "9000kwh")

print(isinstance(tesla_car, Car))
print(isinstance(tesla_car, ElectricCar))

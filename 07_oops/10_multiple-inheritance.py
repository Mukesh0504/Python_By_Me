# Problem: Create two classes Battery and Engine, and let the ElectricCar class inherit from both, demonstrating multiple inheritance.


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

    @property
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


class Battery:
    def Battery_info(self):
        return "This is Battery"


class Engine:
    def Engine_info(self):
        return "This is Engine"


class ElectricCarTwo(Battery, Engine, Car):
    def __init__(self, model, brand, electric_car):
        super().__init__(brand, model)
        self.electric_car = electric_car

    def electric_car_desc(self):
        return f"{self.electric_car} Electric car runs without the petrol or Diesel"


my_new_tesla = ElectricCarTwo("Tesla", "Model S", "Tesla's")

print(my_new_tesla.Engine_info())
print(my_new_tesla.Battery_info())
print(my_new_tesla.electric_car_desc())


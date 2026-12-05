# Problem: Add a method to the Car class that displays the full name of the car (brand and model).

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model


mycar = Car("Suzuki", "maruti")
print(mycar.brand)
print(mycar.model)


my_new_car = Car("Tata", "nexon")
print(my_new_car.brand)

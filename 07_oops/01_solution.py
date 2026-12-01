# Problem: Create a Car class with attributes like brand and model. Then create an instance of this class.


class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model


mycar = Car("suzuki", "maruti")
print(mycar.brand)
print(mycar.model)

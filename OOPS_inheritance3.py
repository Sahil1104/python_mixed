#Define a Vehicle class with brand and model. Then create a Car class that inherits it and adds seats. Print all the attributes.

class vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
class Car(vehicle):
    def __init__(self, brand, model,seat):
        super().__init__(brand, model)
        self.seat = seat
    def display(self):
        print("my car brand is ", self.brand, "model is", self.model, "no of seats" , self.seat)
car1= Car("honda","amaze",4)
car1.display()

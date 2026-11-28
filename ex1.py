class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def start_engine(self):
            print(f"The{self.color} {self.brand} is strting!")

car1 = Car("Toyota", "red")
car2 = Car("Honda", "blue")

print(car1.brand)
print(car2.color)

car1.start_engine()


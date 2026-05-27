from main import car


class car_model(car):
    num = 25000

    def getPrice(self):
        return f"{self.num}: {self.name}"
obj = car_model()
obj.name = obj.getName()
obj.price = obj.getPrice()
print(obj.price)

class product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} : {self.price}"


kala = product("benz", 10000)
print(kala)

class Customer:
    def __init__(self, name):
        self.name = name


class Reseller(Customer):
    def __init__(self, name, level):
        super().__init__(name)
        self.level = level

    def __str__(self):
        return f"{self.name}"


cust = Customer("Laptop")
resel = Reseller("Laptop", 1)
print(resel)

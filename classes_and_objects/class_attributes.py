class product:
    tax_rate = 0.09

    def __init__(self, name):
        self.name = name


print(product.tax_rate)
p = product("laptop")
print(p.tax_rate)

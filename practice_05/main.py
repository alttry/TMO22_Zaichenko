class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def raise_price(self, amount):
        self.price += amount
        return self.price


a = Product("Тетрадь", 12)
b = Product("Ручка", 9)

print(a.name, a.price)
print(b.name, b.price)
print(a.raise_price(4))
print(a.price, b.price)

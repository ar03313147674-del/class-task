class Temperature:

    def __init__(self,celcius):
        self.celcius = celcius
    def to_farenhite(self):
        farenhite = (self.celcius * 9/5) + 32
        return farenhite
    def to_kelvin(self):
        kelvin = self.celcius + 273.15
        return kelvin 

temp1 = Temperature(32)
print(temp1.to_farenhite()) 


# ecommerece store

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


# CartItem class
class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    
    def item_total(self):
        return self.product.price * self.quantity



product1 = Product("Shirt", 1200)
product2 = Product("Shoes", 2500)
product3 = Product("Cap", 300)


cart_item1 = CartItem(product1, 2)   
cart_item2 = CartItem(product2, 1)   
cart_item3 = CartItem(product3, 3)   


total_bill = (
    cart_item1.item_total() +
    cart_item2.item_total() +
    cart_item3.item_total()
)    
        

print("Total Bill:", total_bill)

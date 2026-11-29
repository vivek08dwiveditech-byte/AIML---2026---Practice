class shopping():
    def __init__(self,product,brand,qyt,size,payment_mode,price):
        self.product = product
        self.brand=brand
        self.qyt=qyt
        self.size= size
        self.payment_mode =payment_mode
        self.price = price      

    def buy(self):
        return 'purchase successfully'

class blinkit(shopping):
    # def __init__(self,rel_price):
    #     super().__init__()
    pass

    def gst(self):
        self.price=self.price*0.18 + self.price

my_product = blinkit('stepeler','kangaroo',1,None,'upi',75)
my_product_2 = blinkit('Coldrinks','Pepsi',1,'L','Cash',50)
my_product_3 = blinkit('Coldrinks','Pepsi',1,'S','Cash',20)

result = my_product.buy()
result_2= my_product_2.buy()
result_3= my_product_3.buy()

print(result)

my_product.gst()
my_product_2.gst()
my_product_3.gst()

my_product_2.brand='Cocacola'

print(my_product.__dict__)
print(my_product_2.__dict__)
print(my_product_3.__dict__)



print(my_product_2.payment_mode)
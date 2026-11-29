
import menu
import asyncio
class food:
    def __init__(self,food_id,name,price):
        self.food_id=food_id
        self.name=name
        self.price=price
        self.__price=price
        


    def get_price(self):
        return self.__price

    def set_price(self,price):
        self.__price=price


    def check_price(self):
        if self.__price<0:
            raise ValueError("negative price cant be accepted")
            
    def calc_bill(self,quantity):
        total=self.__price*quantity
        print("your bill is : ",total)

        
    def display(self):
        print("food ID: ",self.food_id,"Food Name: ",self.name,"Price: ",self.__price)




class order:
    def __init__(self):
        self.food_items={}

    def add_items(self,name,price,quantity):
        self.food_items[name]=(price,quantity)

    def display_order(self):
        for name,details in self.food_items.items():
            price,quantity=details
            print("food name: ",name)
            print("price: ",price)
            print("quantity: ",quantity)

    async def place_order(self):
        print("place your order")
        await asyncio.sleep(2)
        print("order placed!!!")

    async def prep_food(self):
        print("food is under prep...")
        await asyncio.sleep(3)
        print("food is prepared")

    async def main(self):
        await self.place_order()
        await self.prepare_food()


            
# ============================================main===============================================

menu.display_menu()

try:
    
    f1=food(100,"pizza",250)
    f2=food(101,"coffee",150)
    f1.check_price()
    f2.check_price()

except ValueError as e:
    print("error",e)

print("org price: ",f1.get_price())
f1.set_price(300)
print("New price: ",f1.get_price())

f1.display()
f2.display()

f1.calc_bill(2)
f2.calc_bill(5)

o1=order()

o1.add_items("pizza",250,3)
o1.add_items("coffee",150,4)
o1.add_items("pasta",300,2)

o1.display_order()

# with open("cust_order.txt","w")as f:
#     f.write("food name: "+o1.name+"price: "+(str(o1.price))+"quantity:  "+(str(o1.quantity)))
    
#     f.write("total bill: "+str(total))

# f.close()
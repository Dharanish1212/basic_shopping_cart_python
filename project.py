users={
    "Dharanish":"12122002",
    "Admin":"1234"
}

def login():
    attempt=3
    while attempt>0:
       username=input("Enter a Username: ")
       password=input("Enter a Password :")
       if username in users and users[username]== password:
            print("Login successful")
            return True
       else:
            attempt-=1
            print(f"Invalid username or password.attempts left: {attempt}\n")
    print("Login Failed Exiting Program")
    return False

def discount(func):
    def wrapper(*args,**kwargs):
        total=func(*args,**kwargs)
        if total>2000:
            print("10% discount")
            total=total*0.9
        return total
    return wrapper

def tax(func):
    def wrapper(*args,**kwargs):
        total=func(*args,**kwargs)
        print("applying 5% GST")
        total=total*1.05
        return total
    return wrapper


class Product:
    def __init__(self,product_id,name,price,stock):
        self.product_id=product_id
        self.name=name
        self.price=price
        self.stock=stock


class Cart():
    def __init__(self):
        self.items={}
    def add_items(self,product):
        if product.stock<=0:
            print("product out of stock")
            return
        if product.product_id in self.items:
            self.items[product.product_id] +=1
        else:
            self.items[product.product_id]=1
        product.stock-=1
        print(f"added {product.name} to the cart")

    def remove_items(self,product):
        if product.product_id not in self.items:
            print("product not in the cart")
            return
        self.items[product.product_id] -=1
        product.stock+=1

        if self.items[product.product_id]==0:
            del self.items[product.product_id]
        print(f"removed {product.name} from the cart")


    def show_cart(self,products):
        if not self.items:
            print("your cart is empty")
            return
         

        print("\n CART items")
        for pid,qty in self.items.items():
            prod=products[pid]
            print(f"{prod.name}-Qty:{qty}-price:{prod.price} each")
            print("-------------------\n")
    @tax        
    @discount
    def calculate_total(self,products):
        total=0
        for pid,qty in self.items.items():
            prod=products[pid]
            prod_price=prod.price*qty
            total+=prod_price
        return total
        

    def clear_cart(self):
        self.items.clear()

products = {
        1:Product(1,"phone",70000,10),
        2:Product(2,"play station",50000,20),
        3:Product(3,"xbox",25000,15),
        4:Product(4,"Iphone",90000,5),
        5:Product(5,"laptop",40000,20)
    }



cart = Cart() 


def display_product():
    print("\n----Product value")
    for p in products.values():
         print(f"{p.product_id}. {p.name} - ₹{p.price} - Stock: {p.stock}")
    print("------------------------\n")
if login():
    while True:
        display_product()
        print("1.Add Item")
        print("2.Remove product")
        print("3.show cart")
        print("4.checkout")
        print("5.exit")

        choice=int(input("enter your choice:"))

        if choice==1:
            pid=int(input("enter the product ID:"))
            if pid in products:
                cart.add_items(products[pid])
            else:
                print("enter the valid number")

        elif choice==2:
            pid=(int(input("enter the product ID:")))
            if pid in products:
                cart.remove_items(products[pid])
            else:
                print("invalid product ID")

        elif  choice==3:
            cart.show_cart(products)

        elif choice==4:
            total=cart.calculate_total(products)
            print(f"final amount: ₹{total}\n")
        elif choice==5:
            print("thank ypu for using")
            break
        else:
            print("Invalid choice, Try again")



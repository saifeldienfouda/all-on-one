
class SIC :
    def __init__(self, C_Type=['Shirt','Pants','Shoes'], Brand=['Lacost','Zara','Nike'],Price=[112,216,156]):
        self.C_Type = C_Type
        self.Brand = Brand
        self.Price = Price

    def process (self):
        print("//////////////// Welcome in SIC store ////////////////")
        print("What do you want to buy?")
        print('1.Shirt')
        print('2.Pants')
        print('3.Shoes')
        print('4.Full outfit')
        print('5.Want to leave?')
        while True:
            print()
            choise = int(input("Shirt or Pants or Shoes or Full outfit??"))
            print()
            if choise == 1:
                print("........Your order is ",self.C_Type[0],"from",self.Brand[0],"........")
                print("........The price before dicount is",self.Price[0],"........")
                new_p = int(self.Price[0] * 0.4)
                print("........The price after our great discount is",new_p,"........")
            elif choise == 2:
                print("........Your order is ",self.C_Type[1],"from",self.Brand[1],"........")
                print("........The price before dicount is",self.Price[1],"........")
                new_p1 = int(self.Price[1] * 0.3)
                print("........The price after our great discount is",new_p1,"........")
            elif choise == 3:
                print("........Your order is ",self.C_Type[2],"from",self.Brand[2],"........")
                print("........The price before dicount is",self.Price[2],"........")
                new_p2 = int(self.Price[2] * 0.5)
                print("........The price after our great discount is",new_p2,"........")
            elif choise == 4:
                print("........Your order is ",self.C_Type[0],"and",self.C_Type[1],"and",self.C_Type[2],"........")
                Total_p = int(self.Price[0]+self.Price[1]+self.Price[2])
                print("........Total price before dicount is",Total_p,"........")
                new_p3 = int((self.Price[0] * 0.4) + (self.Price[1] * 0.3) + (self.Price[2] * 0.5) )
                print("........The price after our great discount is",new_p3,"........")
            elif choise == 5:
                print("Alsalam 3alykom \U0001FAE1\U0001FAE1")
                break
            else:
                print('This is not an option\nPlease make your choise between: [1 To 5]\nBased on what you want')
operation = SIC()
operation.process()



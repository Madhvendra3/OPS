class computer:
    def __int__(self):
        self.__maxprice = 500
    def sell(self):
        print("Selling price: {}".format(self.__maxprice))    
    def sellmaxprice(self,price):
        self.__maxprice = price
c = computer()        
c.sell()
c.__maxprice = 1000
c.sell()
c.sellmaxprice(1000)
c.sell()    
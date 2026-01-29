class computer:
 def __init__(self):
  self.maxprice=900
 def sell(self):
  print("maximum prize is",self.maxprice)
c=computer()
c.sell()
c.maxprice=1000
c.sell()

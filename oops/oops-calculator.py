class calculator:
    def __init__(self,n):
        self.n=n
    def square(self):
        print(f"sq is : {self.n*self.n}")
    def squaroot(self):
        print(f"sq is : {self.n**1/2}")
a=calculator(4)
a.square()
a.squaroot()
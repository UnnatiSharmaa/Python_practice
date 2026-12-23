import random
class Train:
    def __init__(self,trainno):
        self.trainno=trainno
    def book(self,fromm,to):
        print(f"ticket is booked in train no. {self.trainno},from {fromm} to {to}")
    def getStatus(self):
         print(f"ticket is booked in train no. {self.trainno} is running successfully ")

    def getFare(self,fromm,to):

        print(f"ticket is booked in train no. {self.trainno}, from {fromm} to {to} is {random.randint(100,555)}")

t= Train(1245)

t.book("agra","ranchi")
t.getFare("agra","ranchi")
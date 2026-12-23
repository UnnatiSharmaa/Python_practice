class employ:
    a=1
    @classmethod #decorator
    def show(cls):
        print(f"the class value of a is {cls.a}")

    @property
    def name(self):
        return self.fname
    @name.setter
    def name (self,value):
        self.fname=value.split(" ")[0]
        self.lname=value.split(" ")[1]

e=employ()
e.a=45
e.name="harry j"
print(e.lname)
e.show()
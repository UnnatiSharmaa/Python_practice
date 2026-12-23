class employ:
    a=1
    @classmethod #decorator
    def show(cls):
        print(f"the class value of a is {cls.a}")

e=employ()
e.a=45
e.show()
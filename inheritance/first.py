class employee:
    company="wipro"
    def show(self):
        print(f"The name is {self.name} and the salary is {self.salary}")

# class programmer:
#     def show(self):
#             print(f"The name is {self.name} and the salary is {self.salary}")

#     def lang(self)  :
#          print(f"The lang is {self.lang}")
class programmer(employee):
    company="tcs"
    def lang(self)  :
         print(f"The lang is {self.lang}")

a=employee()
b=programmer()
print(a.company, b.company)
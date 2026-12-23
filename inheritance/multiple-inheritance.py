class employee:
    company="wipro"
    def show(self):
        print(f"The name is {self.company}" )

class coder:
    langu="python"
    def print_lang(self):
        print(f"best lang is {self.langu}")

class programmer(employee,coder):
    company="tcs"
    def lang(self)  :
         print(f"The lang is {self.lang}")

a=employee()
b=programmer()
print(a.company, b.company)
b.show()
b.print_lang()
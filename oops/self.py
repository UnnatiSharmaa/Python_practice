class Employee:
   
    lang="german"
    salary=120000

    def getInfo(self): # self is mandatory**
        print(f"the language is {self.lang}")
    @staticmethod
    def greet():
        print ("good morning")
harry=Employee()
harry.name="harshh"
harry.lang="py" #instance attribute takes preference
print(harry.lang,harry.salary,harry.name)

rohan=Employee()
print(rohan.lang)
harry.greet()
harry.getInfo() # this is equal to Employee.getInfo(harry)

# here name is instance / object attribute and lang and salary are class attribute as they directly belong to the class

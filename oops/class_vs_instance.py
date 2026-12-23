class Employee:
   
    lang="german"
    salary=120000

harry=Employee()
harry.name="harshh"
harry.lang="py" #instance attribute takes preference
print(harry.lang,harry.salary,harry.name)

rohan=Employee()
print(rohan.lang)

# here name is instance / object attribute and lang and salary are class attribute as they directly belong to the class

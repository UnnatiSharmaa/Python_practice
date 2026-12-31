class Employee:
    salary=234
    increment=20
    @property
    def salaryafterinc(self):
        return (self.salary + self.increment)
e=Employee()
print(e.salaryafterinc)
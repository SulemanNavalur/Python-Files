class Person:
    def __init__(self,ename,egender,eage):
        self.name = ename 
        self.gender = egender 
        self.age = eage 

    def __str__(self):
        return f"{self.name} {self.gender} {self.age}"


class Employee(Person):
    def __init__(self,name,gender,age,salary):
        Person.__init__(self,name,gender,age) 
        self.salary = salary 

    def __str__(self):
        return f"{Person.__str__(self)} {self.salary}"

    def __lt__(self,second_employee):
        return self.salary < second_employee.salary 

fobj = open("records.txt","r")
employees = []
for line in fobj:
    columns = line.split()

    name = columns[0]
    gender = columns[1]
    age = int(columns[2])
    salary = int(columns[3])

    employee = Employee(name,gender,age,salary)
    employees.append(employee)

for employee in employees:
    print(employee)
print()

employees.sort(key = lambda employee:employee.age) 

for employee in employees:
    print(employee)
print()


# instance attribute
class calculator:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def addition(self):
        return self.x + self.y
    def subtraction(self):
        return abs(self.x - self.y)
    def multiplication(self):
        return self.x * self.y
    def division(self):
        if self.y==0:
            print("division with zero can't be possible")
        else:
            return self.x / self.y
user1 = calculator(10,20)
print(user1.addition())
print(user1.subtraction())
print(user1.multiplication())
print(user1.division())
print(user1.x,user1.y) # we can access instance attribute out side of the class also
print()
user2 = calculator(50,10)
print(user2.addition())
print(user2.subtraction())
print(user2.multiplication())
print(user2.division())

# class attribute
class calculator:
    x = int(input("enter num 1: "))
    y = int(input("enter num 2: "))
    # def __init__(self):
    #     self.x=calculator.x
    #     self.y=calculator.y
    def addition():
        # global x
        # global y
        return calculator.x+calculator.y
    def subtraction():
        return calculator.x - calculator.y
    def multiplication():
        return calculator.x * calculator.y
    def division():
        if calculator.y==0:
            return "division can't be posssible with 0"
        else:
            return calculator.x/calculator.y
        
user1=calculator
print(user1.addition())

# global attribute
x=int(input("enter num 1: "))
y=int(input("enter num 2 "))
class calculator:
    def addition():
        # global x,y
        return x+y
    def subtraction():
        # global x,y
        return x-y
    def multiplication():
        return x*y
    def division():
        try:
            return x/y
        except ZeroDivisionError as e:
            return e
user1 = calculator
print(user1.addition())
print(user1.division())

# encapsulation 
class employee:
    def __init__(self,name,Id,salary,project):
        self.name=name
        self.Id=Id
        self._project=project
        self.__salary=salary
    def emp_details(self):
        print("employee name is",self.name,"id is",self.Id,"and working on project",self._project)
    def emp_salary(self):
        return self.__salary
emp1=employee("sneha",101,200000,"data engineer")
print(emp1.name)
print(emp1.Id)
print(emp1._project)
# print(emp1.__salary) # we can't access protect attribute directly out side of the class
print(emp1.emp_salary())
emp1.name="pavithra"   # we can modify the public attribute
print(emp1.name)
emp1.Id=102
print(emp1.Id)
emp1._project="data analytics"
print(emp1._project)  # we can modify the protect attribute also
emp1.__salary=15000
print(emp1.emp_salary()) # we can't modify the private attribute also
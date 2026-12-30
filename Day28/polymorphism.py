class Tcs:
    def employee1(self):
        print("Tcs Employee1")
class Amazon(Tcs):
    def employee1(self):
        print("Amazon Employee1")
# e1 = Tcs()
E1 = Amazon()
# e1.employee1()
E1.employee1()

# creating objects by using loops
class Tcs:
    def employee1(self):
        print("Tcs Employee1")
class Amazon:
    def employee1(self):
        print("Amazon Employee1")
lst_employees =[Tcs(),Amazon()]
for e in lst_employees:
    e.employee1()

class Tcs:
    def employee1(self):
        print("Tcs Employee1")
class Amazon(Tcs):
    def employee1(self):
        print("Amazon Employee1")
E1 = Amazon()
# e1.employee1()
E1.employee1()
Tcs.employee1()

class Tcs:
    def employee1(self):
        print("employee1")
class Amazon(Tcs):
    def employee1(self):
        super().employee1()
        print("employee1 Amazon")
E1 = Tcs()
E1.employee1()

def add1(a,b):
    return a+b
def add1(a,b,c):
    return a+b+c
def add1(a,b,c,d):
    return a+b+c+d
print(add1(10,20,30,40)) # it will take only last updated function

# Method Overloading - default arguments, variable length arguments
# by using default arguments
def add2(a,b,c=0,d=0):
    return a+b+c+d
print(add2(10,20))
print(add2(10,20,30))
print(add2(10,20,30,40))

# by using variable length arguments
def add3(*a):
    return sum(a)
print(add3(10,20))
print(add3(10,20,30,40))
print(add3(10,20,40,32,54,29))

# operator overloading
# + ---> __add__()
a=10
b=20
print(a+b)
l1=[10,20]
l2=[30,40]
print(l1+l2)
str1='sneha'
str2='latha'
print(str1+str2)

# banking_system(calculate_interest())
# payment_gateway(make_payments())
# area_calculator(calculate_area())
# Notification system (send_notification)

# creating objects by using loops
class Tcs:
    def employee1(self):
        print("Tcs Employee1")
class Amazon:
    def employee1(self):
        print("Amazon Employee1")
lst_employees =[Tcs(),Amazon()]
for e in lst_employees:
    e.employee1()

# Area Calculator
class square:
    def __init__(self,s):
        self.s=s
    def calculate_area(self):
        return "the area of square is:",self.s*self.s
class triangle:
    def __init__(self,base,height):
        self.b=base
        self.h=height
    def calculate_area(self):
        return "The area of triangle is:",0.5*self.b*self.h
class rectangle:
    def __init__(self,length,breadth):
        self.l=length
        self.b=breadth
    def calculate_area(self):
        return "The area of rectangle is:", self.l*self.b
class rhombus:
    def __init__(self,d1,d2):
        self.d1=d1
        self.d2=d2
    def calculate_area(self):
        return "The area of rhombus is:",0.5*self.d1*self.d2
lst = [square(10),triangle(10,10),rectangle(10,20),rhombus(10,10)]
for i in lst:
    print(i.calculate_area())
    
# banking_system(calculate_interest())
class sbi:
    def __init__(self,loan_amount,time_period,):
        self.amt=loan_amount
        self.time=time_period
    def persnal_loan(self):
        loan = self.amt + (self.amt*self.time*12)/100
        return loan
    def home_loan(self):
        return (self.amt*self.time*6)/100
    def gold_loan(self):
        return (self.amt*self.time*0.80)/100
class indian:
    def __init__(self,loan_amount,time_period,):
        self.amt=loan_amount
        self.time=time_period
    def persnal_loan(self):
        loan = self.amt + (self.amt*self.time*12)/100
        return loan
    def home_loan(self):
        return (self.amt*self.time*6)/100
    def gold_loan(self):
        return (self.amt*self.time*0.80)/100
class icici:
    def __init__(self,loan_amount,time_period,):
        self.amt=loan_amount
        self.time=time_period
    def persnal_loan(self):
        loan = self.amt + (self.amt*self.time*12)/100
        return loan
    def home_loan(self):
        return (self.amt*self.time*6)/100
    def gold_loan(self):
        return (self.amt*self.time*0.80)/100
class hdfc:
    def __init__(self,loan_amount,time_period,):
        self.amt=loan_amount
        self.time=time_period
    def persnal_loan(self):
        loan = self.amt + (self.amt*self.time*12)/100
        return loan
    def home_loan(self):
        return (self.amt*self.time*6)/100
    def gold_loan(self):
        return (self.amt*self.time*0.80)/100
class union:
    def __init__(self,loan_amount,time_period,):
        self.amt=loan_amount
        self.time=time_period
    def persnal_loan(self):
        loan = self.amt + (self.amt*self.time*12)/100
        return loan
    def home_loan(self):
        return (self.amt*self.time*6)/100
    def gold_loan(self):
        return (self.amt*self.time*0.80)/100
user = [sbi(10000,12),indian(20000,12),icici(40000,12),hdfc(15000,12),union(16000,12)]
for i in user:
    print(i.persnal_loan())
    print(i.home_loan())
    print(i.gold_loan())
    print()



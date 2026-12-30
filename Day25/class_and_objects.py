class PFS71:
    python_trainer="nandini" # attribute
     # constructor
    def __init__(self,std_name,std_id,std_marks):
        # instance attributes
        self.s_name=std_name
        self.s_id=std_id
        self.s_marks=std_marks
    def std_details(self):
        print("student name is",self.s_name,"id is",self.s_id," and marks are",self.s_marks)
    def attend_class(self):
        print("attend the class")
    def exam(self):
        print("writing the exam")
    def mock_interviews(self):
        print("attending mock interview")
student1=PFS71("sneha",101,98)
student2=PFS71("pavithra",101,98)
print(student1.python_trainer)
student1.std_details()
print(student2.python_trainer)
student2.std_details()

class employee:
    # name=input("enter your name: ")
    def login(self):
        print("please login on time")
    def meeting(self):
        print("the employee ia in meeting")
    def works(self):
        print("the employee has work")
employee1= employee
employee1.login()
employee1.meeting()
employee1.works()
print()
employee2=employee
print(employee2.name)
employee2.login()
employee2.meeting()
employee2.works()
print()
employee3=employee
employee3.works()
employee3.meeting()
employee3.works()

class company:
    campany_name='Codegnan'
    location='Hyderabad'
    @classmethod   # if we use this it will consider as class method
    def placements(self):  # class method
        print("placements")
    @staticmethod
    def drive():
        print("conduct drive")
    # constructor
    def __init__(cls,emp_name,emp_id,emp_sal):
        # instance methods
        cls.e_name=emp_name
        cls.e_id=emp_id
        cls.e_sal=emp_sal
    # def __init__()
    def emp_details(cls):
        print("employee name is",cls.e_name,"id is",cls.e_id,"and salary is",cls.e_sal)
emp1=company("sneha",101,200000)
emp2=company("pavithra",102,200000)
emp3=company("muskan",103,200000)
company.placements()
emp1.emp_details()
emp2.emp_details()
emp3.emp_details()
company.drive()

# here we are using the balance class attribute
class ATM:
    balance=200000 # class attribute
    def __init__(self,card_no,pin):
        self.card_no=card_no
        self.pin=pin
    def withdraw(self,amount):
        self.amount=amount
        # global balance
        if self.amount<ATM.balance:
            ATM.balance = ATM.balance - amount
            print("withdraw successfull")
            print("your current balance:",self.balance)
        else:
            print("Insufficient balance")
    def deposit(self,amount):
        self.amount=amount
        # global balance
        if self.amount>0:
            ATM.balance = ATM.balance+self.amount
            print("deposit succesfull")
            print("your current balance:",ATM.balance)
        else:
            print("amount can't be negative")
    def balance_check(self):
        print("Your current balance is",ATM.balance)
user1 = ATM(12345678,1234)
user1.deposit(20000)
user1.balance_check()

balance=200000
class ATM:
    def __init__(self,card_no,pin):
        self.card_no=card_no
        self.pin=pin
    def withdraw(self,amount):
        self.amount=amount
        global balance
        if self.amount<balance:
            balance = balance - amount
            print("withdraw successfull")
            print("your current balance:",self.balance)
        else:
            print("Insufficient balance")
    def deposit(self,amount):
        self.amount=amount
        global balance
        if self.amount>0:
            balance = balance+self.amount
            print("deposit succesfull")
            print("your current balance:",balance)
        else:
            print("amount can't be negative")
    def balance_check(self):
        print("Your current balance is",balance)
user1 = ATM(12345678,1234)
user1.withdraw(10000)
user1.deposit(20000)
user1.balance_check()
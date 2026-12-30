# Single inheritance
class company:
    company_name='codegnan'
    def Rules(self):
        print("work under the company")
class Employee(company):
        def work(self):
            print("employee work")
emp1=Employee()
emp1.work()
emp1.Rules()

# multiple inheritance
class Employee1:
    def frontend(self):
        print("employee1 is working on HTML project")
class Employee2:
    def backend(self):
        print("employee2 is working on PYTHON project")
class Final_project(Employee1,Employee2):
    def production(self):
        print("Production Succesfully done")
p=Final_project()
p.frontend()
p.backend()
p.production()

# Multi-level inheritance
class ceo():
    def idea(self):
        print("Idea for work")
class manager(ceo):
    def assign_task(self):
        print("task Implementation")
class employee(manager):
    def work(self):
        print("Doing work")
e1=employee()
e1.idea()
e1.assign_task()
e1.work()

# Hierarchal inheritance
class company: # single parents
    def Rules(self):
        print("folow the company rules")
class hr(company): # child 1
    def hiring(self):
        print("hiring the eployees")
class development(company): # child 2
    def building_websites(self):
        print("developing the websites")
class sales(company): # child 3
    def sales(self):
        print("doing sales for the company")
h = hr()
h.Rules()
h.hiring()
print()
d = development()
d.Rules()
d.building_websites()
print()
s = sales()
s.Rules()
s.sales()

# Hybrid inheritance 
class student:
    def reading(self):
        print("student is reading for exams")
class working_proffesional:
    def work(self):
        print("employee is working")
class working_student(student,working_proffesional): # Multiple inferitance 
    def task(self):
        print("student is working and continuing the studies")
class internship(working_student):
    def intern(self):
        print("student is joined in a company as intern")
class fulltime(internship): # single inheritance
    def project(self):
        print("student is continues as fulltime employee in a company")
student1 = fulltime()
student1.reading()
student1.work()
student1.task()
student1.intern()
student1.project()

# Single inheritance
class company:
    def __init__(self,company_name,company_location):
        self.company_name=company_name
        self.company_location=company_location
    def company_details(self):
         print("company name is",self.company_name,"and is located in",self.company_location)
    def Rules(self):
        print("work under the company")
class Employee(company):
        def work(self):
            print("employee work")
emp1=Employee('CODEGNAN','HYDERABAD')
emp1.company_details()
emp1.work()
emp1.Rules()
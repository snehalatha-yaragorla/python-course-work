# run time error
print(10/0)

# zero division error
a=int(input())
b=int(input())
print(a/b)

try:
    a=int(input())
    b=int(input())
    print(a/b)
except:
    print("code has zero division error")
else:
    print("code doesn't have any error")
finally:
    print("code executed")

try:
    a=int(input())
    b=int(input())
    print(a/b)
except ZeroDivisionError as e:
    print(e)
    print("code has zero division error")
else:
    print("code doesn't have any error")
finally:
    print("code executed")

# handling multiple excepts blocks for one try block
try:
    a=int(input())
    b=int(input())
    print(a/b)
except ZeroDivisionError as e:
    print(e)
    print("code has zero division error")
except ValueError as e:
    print(e)
else:
    print("code doesn't have any error")
finally:
    print("code executed")

# raise keyword
def div(x,y):
    if y==0:
        raise ZeroDivisionError()
    return x/y
d=div(10,2)
print(d)
# exception handling
# try:
#     div(10,0) # error code
# except:
#     print("division with zero")

# custom exception
# if user want to create an exception we can use / we can call it as custom exception
class NegativeBalanceError(Exception):
    pass
def withdraw(amount):
    balance = 200000
    if amount < 0:
        raise NegativeBalanceError()
    return f'{amount} withdrawn,current balance is {balance-amount}'
# print(withdraw(1000))
try:
    # withdraw(-600)
    a = withdraw (10000)
    print(a)
except:
    print('amount is negative')

# Another Error - age error
class AgeError(Exception):
    pass
def Age(age):
    if age<18:
        raise AgeError()
    return age
try:
    # Age(16)
    a=Age(20)
    print(a)
except:
    print("age is not valid")

# invalid credential 
class InvalidLoginCredantials(Exception):
    pass
def login(user_name,password):
    if user_name!='sneha@gmail.com' and len(password)<8:
        raise InvalidLoginCredantials("user_name is not valid")
    return 'login Successful'
try:
    # l = login("sneha@gmail.com",'pavi@2004')
    l = login('pavi@gmail.com','pavi.2303')
    print(l)
except:
    print("username/password is not valid")


class InvalidLoginCredantials(Exception):
    pass
def login(user_name,password):
    user=['sneha@gmail.com','pavithra@gmail.com','muskan@gmail.com','tharuny@gmail.com','prassana@gmail.com']
    if user_name not in user and len(password)<8:
        raise InvalidLoginCredantials("user_name is not valid")
    return 'login Successful'
try:
    # l = login("sneha@gmail.com",'pavi@2004')
    l = login('pavi@gmail.com','pavi.2303')
    print(l)
except:
    print("username/password is not valid")
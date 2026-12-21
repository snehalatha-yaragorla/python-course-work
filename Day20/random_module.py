# # Random Password Generator
# import random
# characters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
# characters += 'abcdefghijklmnopqrstuvwxyz'
# characters += '0123456789'
# characters += '@#$&*!?^%'
# password = ''
# password_length = int(input())
# for i in range(password_length):
#     password += random.choice(characters)
# print(password)

# char = 'abcd1234ABCD'
# print(random.choice(char))

# import random
# lwr = 'abcdefghijklmnopqrstuvwxyz'
# upr = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
# dgt = '0123456789'
# spl = '!@#$%^&*?'
# all = upr+lwr+dgt+spl
# leng = 8
# password = []
# password.append(random.choice(lwr))
# password.append(random.choice(upr))
# password.append(random.choice(dgt))
# password.append(random.choice(spl))
# for i in range(leng-4):
#     password.append(random.choice(all))
# random.shuffle(password)
# random_password = "".join(password)
# print(random_password)

# # 1.find the frequency or occurance of each and every character in a given string
# string = 'snehalatha'
# d={}
# for i in string:
#     if i in d:
#         d[i] += 1
#     else:
#         d[i] = 1
# print(d)
# # for i in d:
# #     if d[i] >1:
# #         print(i,end=" ")

# # by using built-in function
# from collections import Counter
# string = 'snehalatha'
# f = Counter(string)
# print(f)

# print(f['z'])
# # print(d['z']) # key error 

# # snake and ladder
# import random
# count=0
# rolls=0
# while True:
#     input("click enter to throw the dice:")
#     dice = random.randint(1,6)
#     if count+dice <= 100:
#         count+= dice
#     print(f'your dice value is {dice}')
#     print(f" your are at {count} position")
#     rolls+=1
#     if count == 100:
#         print(f"you win at {rolls} rolls")
#         break

# snake and ladders for 2 players
import random 
count1=0
count2=0
rolls1=0
rolls2=0
while True:
    input("player1 Click enter to throw the dice:")
    dice = random.randint(1,6)
    if count1+dice <= 100:
        count1 += dice
        if count1 == 35:
            count1-=12
            print("oops! you got a snake,you are at ",count1," position")
        elif count1 == 54:
            count1 -= 40
            print("oops! you got a snake,you are at ",count1," position")
        elif count1 == 72:
            count1 -= 37
            print("oops! you got a snake,you are at ",count1," position")
        elif count1 == 98:
            count1 -= 96
            print("oops! you got a snake,you are at ",count1," position")
        if count1 == 14:
            count1 += 10
            print("Hey congrats! you got a ladder,you are at ",count1," position")
        elif count1 == 35:
            count1 += 35
            print("Hey congrats! you got a ladder,you are at ",count1," position")
        elif count1 == 60:
            count1 += 29
            print("Hey congrats! you got a ladder,you are at ",count1," position")
        elif count1 == 72:
            count1 += 23
            print("Hey congrats! you got a ladder,you are at ",count1," position")
    print(f'player1 your dice value is {dice}')
    print(f"player1 your are at {count1} position")
    rolls1+=1  
    input("player2 Click enter to throw the dice:")
    dice = random.randint(1,6)
    if count2+dice <= 100:
        count2 += dice
        if count2 == 35:
            count2-=12
            print("oops! you got a snake,you are at ",count2," position")
        elif count2 == 54:
            count2 -= 40
            print("oops! you got a snake,you are at ",count2," position")
        elif count2 == 72:
            count2 -= 37
            print("oops! you got a snake,you are at ",count2," position")
        elif count2 == 98:
            count2 -= 96
            print("oops! you got a snake,you are at ",count2," position")
        if count2 == 14:
            count2 += 10
            print("Hey congrats! you got a ladder,you are at ",count2," position")
        elif count2 == 35:
            count2 += 35
            print("Hey congrats! you got a ladder,you are at ",count2," position")
        elif count2 == 60:
            count2 += 29
            print("Hey congrats! you got a ladder,you are at ",count2," position")
        elif count2 == 72:
            count2 += 23
            print("Hey congrats! you got a ladder,you are at ",count2," position")
    print(f'player2 your dice value is {dice}')
    print(f"player2 your are at {count2} position")
    rolls2+=1
    if count1 == 100:
        print(f"player1 you win at {rolls1} rolls")
        break
    elif count2 == 100:
        print(f"player2 you win at {rolls2} rolls")
        break
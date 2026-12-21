import math as m
print("pi",m.pi)
print("power",m.pow(2,3))
print("ceil",m.ceil(4.2))
print("floor",m.floor(4.9))
print("factorial",m.factorial(50))
print("log value",m.log(10))
print("sin value",m.sin(90))
print("cos value",m.cos(90))
print("tan value",m.tan(180))

# area or circle  - pi*r**2
import math as m
radius=5
area = m.pi*m.pow(radius,2)
print("area of circle",area)

# Random Module
import random as r
print(r.randint(1,6))

import random
print(random.random())

print(random.randrange(1,10))

rakhis = ["designed", "home_made", "silver_rakhi", "thread"]
print(random.choice(rakhis))

print(random.choices(rakhis, k = 3))

numbers = [10,20,30,40,50]
print(random.sample(numbers,3))

random.shuffle(numbers)
print(numbers)

# Sys Module
import sys
print(sys.version)
print(sys.platform)
# print(sys.argv)

import sys
age = 15
if age<18:
    print("not eligible")
    sys.exit()
print("eligible")

print(sys.path)

#platform module
import platform
print(platform.system())
print(platform.release())
print(platform.machine())
print(platform.processor())
print(platform.python_version())

#collections 
# import collections
from collections import Counter
name = "Codegnan"
r = Counter(name)
print(r)
nums = [1, 2, 3, 4, 1, 3, 10, 2, 2]
n = Counter(nums)
print(n)
# d = {} 
# for ch in name:
#     if ch in d:
#         d[ch] += 1
#     else:
#         d[ch] = 1

from collections import defaultdict
d = defaultdict(int)
d["apple"] = 1
print(d["name"])
# dic = {'a':2,'b':5,'c':10}
# print(dic['x'])
# d = {}
# print(d["name"])

from collections import deque
d = deque([1,2,3])
d.append(4)
d.appendleft(10)
d.pop()
d.popleft()
print(d)

#itertools
from itertools import permutations
numbers = [1,2,3,5] # (1,2,3),(2,3,1),(3,2,1),(2,1,3),(3,1,2),(1,3,2) = n!
print(list(permutations(numbers)))

from itertools import combinations
numbers = [1,2,3,4] 
print(list(combinations(numbers,3)))

from itertools import product
a = [1,2,4]
b = ['A','B','C']
print(list(product(a,b)))

# data and time module
from datetime import datetime
now = datetime.now()
print(now)
print()
print(now.year)
print(now.month)
print(now.day)
print()
print(now.hour)
print(now.minute)
print(now.second)

from datetime import date
today = date.today()
print(today)

# manual creation of a date
d = date(2026, 2, 22)
print(d)

from datetime import date, timedelta
today = date.today()
future = today+timedelta(days=30)
print(future)

past = today - timedelta(days=100)
print(past)

from datetime import datetime
now = datetime.now()
print(now.strftime("%H:%M:%S")) # %H, %M, %S, %y
print(now.strftime("%d/%m/%Y"))
print(now.strftime("%d-%m-%Y"))
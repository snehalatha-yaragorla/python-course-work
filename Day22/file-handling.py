# # creating and writing data to a file
# file1=open("students.txt",'w')
# file1.write("Hi students")
# file1.close()

# # reading a file
# file1=open("students.txt",'r')
# data = file1.read()
# print(data)
# file1.close()

# # over writing data in a same file ,previous data will be erased and new data will be added to a file and reading data
# file1=open("students.txt",'w')
# data = "hi pavithra , how are you?"
# file1.write(data)
# file1=open("students.txt",'r')
# data = file1.read()
# print(data)
# file1.close()

# # appending the data to a file and reading the data
# file1=open("students.txt",'a')
# new_data = ' welcome to python programming'
# file1.write(new_data)
# file1=open("students.txt",'r')
# data = file1.read()
# print(data)
# file1.close()

# # adding new data to a existing file and reading the data 
# file1=open("students.txt",'a')
# new_data='''I can do 
# I will definitely achieve this 
# I am the best'''
# file1.write(new_data)
# file1=open("students.txt",'r')
# data = file1.read()
# print(data)
# file1.close()

# # gettin data based on no.of characters
# file1=open("students.txt",'r')
# data = file1.read(11)
# print(data)
# file1.close()

# # getting data by using readline()
# # readline() will read eacha and every line one by one 
# file1=open("students.txt",'r')
# print(file1.readline())
# print(file1.readline())
# file1.close()

# # getting data by using for loop
# file1=open("students.txt",'r')
# for line in file1:
#     print(line)
# file1.close()

# # getting data by using readlines()
# # readlines will return data in a list
# file1=open("students.txt",'r')
# print(file1.readlines())
# file1.close()

# # opening a file by using with
# # by using with we need not close it will automatically close the file
# with open("students.txt",'r') as file1:
#     for line in file1:
#         print(line)

# with open("customers-100.csv",'r') as file1:
#     print(file1.read())

# with open("sample.csv",'w') as file1:
#     file1.write("name,id,marks")

    
# # generator
# def generator(x):
#     yield x
#     yield x+1
#     yield x+2
# result = generator(10)
# # print(result)
# # print(next(result))
# # print(next(result))
# # print(next(result))
# # we have call no.of next functions based on the no.of yield statements
# for i in result:
#     print(i)
# iterable
lst = [10,20,30]
for i in lst:
    print(i)

# iterator
lst_iterator = iter(lst)
print(lst_iterator)
for i in lst_iterator:
    print(i)
# print(next(lst_iterator))
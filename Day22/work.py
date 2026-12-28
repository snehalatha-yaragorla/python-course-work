# # prime numbers from 2 to 1000 storing ina file
# with open('prime.txt','w') as f:
#     for i in range(2,1000):
#         fac=0
#         for j in range(1,i+1):
#             if i%j==0:
#                 fac=fac+1
#                 if fac>2:
#                     break
#         if fac==2:
#             f.write(str(i)+" ")
#             print(end=" ")
# with open("prime.txt",'r') as f:
#     data=f.read()
#     print(data)  

# # shopping cart bill generator
# # cart file
# with open("cart.txt",'w') as f:
#     product=[]
#     quantity=[]
#     items=int(input("enter no.of items: "))
#     for i in range(items):
#         product_name=input("enter your product:")
#         product.append(product_name)
#         quantity_no=int(input("enter your quantity:"))
#         quantity.append(quantity_no)    
#     f.write(str(product))
#     f.write(str(quantity))
# with open("cart.txt",'r') as f:
#     data=f.read()
#     print(data)

# bill file
with open("bill.txt",'w') as f:
    
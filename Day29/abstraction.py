from abc import ABC,abstractmethod
class shape(ABC):
    @ abstractmethod
    def area_calculation(self):
        pass
    @ abstractmethod
    def perimeter_calculation(self):
        pass
class rectangle(shape):
    def __init__(self,l,b):
        self.l=l
        self.b=b
    def area_calculation(self):
        return 'area of rectangle',self.l*self.b
    def perimeter_calculation(self):
        return 'perimeter of rectangle',2*(self.l+self.b)
class square(shape):
    def __init__(self,side):
        self.side=side
    def area_calculation(self):
        return 'area of square',self.side*self.side
    def perimeter_calculation(self):
        return 'perimeter of square',4*self.side
# r = rectangle(10,20)
# print(r.area_calculation())
# print(r.perimeter_calculation())

# s = square(10)
# print(s.area_calculation())
# print(s.perimeter_calculation())

lst = [rectangle(10,20),square(10)]
for i in lst:
    print(i.area_calculation())
    print(i.perimeter_calculation())
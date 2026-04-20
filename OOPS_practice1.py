class Rectangle:
    def __init__(self, length, breadth):
        self.breadth = breadth
        self.length = length
    def area(self):
        return self.breadth * self.length
    def parameter(self):
        return 2*(self.breadth+self.length)
        

Result = Rectangle(5,6)
print(Result.area())
print(Result.parameter())
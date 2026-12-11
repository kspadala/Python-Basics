#Classes are user defined blueprint or prototype
# methods class sum, multiplication, division
# class will have methods, class variables, instance variables, constructor etc
class Calculator:
    num = 100 #class variables
    #default constructor
    def __init__(self, a, b):
        self.first = a
        self.second = b

        print("Called Automatically when object is created")

    def getData(self):
        print("In method")

    def add(self):
        return self.first + self.second + Calculator.num


obj = Calculator(2,3)
obj.getData()
print(obj.add())

obj1 = Calculator(4,5)
obj1.getData()
print(obj1.add())


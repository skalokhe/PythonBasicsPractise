#classes are user defined blueprint o prototype
from loops import OBJ


# calculator is class and sum, multiplication, subtraction etc constant etc.
#methods, class variable, instance variable, constructor etc
#objects for your class
#Construction is method only jst that any object is created then that constructor is called
# in case no constructor the default constructor will be called
#ven if not created default constructor it will be added auto, init is keyword to declare constructor
#self is jst like object reference. self.num or classname.num is ok but you cannot simply call num
#so num is like a global variable so it can e classname. or self.
# self  is a reference to the current instance of the class


#How  Self Works
#When you call a method on an object, Python automatically passes the object itself as the first argument to that method's definition.
# For example, the call my_car.start() is internally converted by Python to something like Car.start(my_car).
# The self parameter in the method definition captures this automatically passed instance.
#How it Works
#When you call a method on an object, Python automatically passes the object itself as the first argument to that method's definition. For example, the call my_car.start() is internally converted by Python to something like Car.start(my_car). The self parameter in the method definition captures this automatically passed instance.
# class variable and instance variable
#class variable : that are created immediately inside class attached to class
#instance variable : inside constructor attached to the object
# constructor  name should be __init__

class Calculator:
    num = 100  #class variable
    #default constructor
    def __init__(self,a,b):
        self.firstnum = a
        self.secondnum = b
        print("in default constructor : will be called as object is created")

    def getData(self):
        print("executing method in class")

    def add(self):
        return self.firstnum  + self.secondnum + self.num + Calculator.num
#out of the class
    #inside the class

calObj = Calculator(2,3) # syntax to create object of class no new keyword needed
calObj.getData()
print(calObj.num)
print(calObj.add())
calObj1=Calculator(4,5)
print(calObj1.add())
print(calObj1.getData())

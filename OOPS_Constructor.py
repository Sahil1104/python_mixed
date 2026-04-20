class Student:
    name = "Karan"
    def __init__(self):
        print("COnstructor is invokeed ")
        print("this is my address and I am same as Object address", self)
    last_name = "shukla"
s1 = Student()
print("my addres is same as self ", s1)
print(s1.name)



#the address of self and the object is same self is the paramater of the constructor
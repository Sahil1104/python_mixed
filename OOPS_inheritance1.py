#Create a Person class with name and age. Then create a Teacher class that inherits from Person and adds a subject attribute. Write methods to display all the details.

class Person:
    def __init__(self, name , age):
        self.name = name 
        self.age = age

class Teacher(Person):
    def __init__(self, subject,name,age):
        super().__init__(name,age)
        self.subject = subject
    def display(self):
        print("MY fav",self.subject," my name is ", self.name,"age",self.age)

Teacher1 = Teacher("maths","Sahil",24)

Teacher1.display()
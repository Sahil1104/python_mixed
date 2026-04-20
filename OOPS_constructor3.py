class Instructor:
    def __init__(self,name):
        self.name = name
    def display(self, subject):
        print("hi my name is ", self.name, "i teach ", subject)


Instruct = Instructor("Sahil")

Instruct.display("python")

        
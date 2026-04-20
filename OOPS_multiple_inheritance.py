class Human:
    def eat(self):
        print("I eat mangoes")
    def work(self):
        print("I can work")



class Male:
    def flirt(self):
        print("I can flirt")
    def work(self):
        print("I can code")


class Boy(Human, Male):
    pass

boy_1 = Boy()
boy_1.flirt()
boy_1.eat()
boy_1.work() # this work method is dervived from the human class 
#because it depends on the priority on how we have inherited the base class in the child class
Male.work(boy_1)
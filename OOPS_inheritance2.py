#Make an Animal class with species and sound. Create a Dog class that inherits from Animal and adds a breed attribute. Test it with an example.


class Animal:
    def __init__(self, species, sound):
        self.species = species
        self.sound = sound 
class Dog(Animal):
    def __init__(self,breed,species, sound):
        self.breed = breed
        super().__init__(species, sound)
    def display(self):
        print("animal breed ", self.species, "animal sound ", self.sound, "animal breed", self.breed)


Dog1 = Dog("german", "DOD", "BAU")

Dog1.display()
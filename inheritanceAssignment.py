
# Create a Motorcycle class that inherits from Vehicle and adds a has_sidecar attribute.
# •Create a Developer class that inherits from both Person and Employee and 
# adds a programming_language attribute.
# •Create a Bird class inheriting from Animal and override eat(). Add a fly() method.
# •Implement multiple inheritance: Create Amphibian inheriting from Swimmer and
#  Walker (define Walker with a walk() method).



#Q1:
class Vehicle:
    def __init__(self,brand):
        self.brand = brand

class Motorcycle(Vehicle):
    def __init__(self,brand,has_sidecar):
        super().__init__(brand)
        self.has_sidecar = has_sidecar



#Q2:
class Person:
    def __init__(self,name):
        self.name = name

class Employe:
    def __init__(self,employe_id):
        self.employe_id = employe_id

class Developer(Person,Employe):
    def __init__(self,name,employe_id,programmming_language):
        Person.__init__(self,name)
        Employe.__init__(self,employe_id)
        self.programming_language = programming_language

#Q3:

class Animal:
    def eat(self):
        print("This animal is eating")

class Bird(Animal):
    def eat(self):
        print("This bird pecks at its food")        

    def fly(self):
        print("This bird is flying")    
a = Bird()
a.eat()

#Q4:
class Swimmer:
    def swim(self):
        print("Swiming")

class Walker:
    def walk(self):
        print("Walks")
class Amphibian(Swimmer,Walker):

    pass        

# class animal:
#   def __init__(self,name):
#     self.name = name
    
#   def speak(self):
#     print(f"The animal name is {self.name}")
    
# # We use super() to access methods of the parent class from the child class.
# class Dog(animal): # inherits from animal class
#   def __init__(self,name,behav):
#     super().__init__(name)
#     self.behav = behav
    
#   def speak(self):
#     print(f"The animal name is {self.name} and its very {self.behav}") 
     
# # animal = animal("Nilisha")
# # animal.speak()

# dog = Dog("Tommy","friendly")
# dog.speak()

class car:
  def __init__(self,color,name):
    self.color = color
    self.name = name
    
  def milage(self):
    print(f"Car color is {self.color} and car name is {self.name} ")
    
# super can be used only inside class and cannot be access variables / attributes , used only inside child class 
class lux(car): # inheriting properties from the main class using super 
  def __init__(self,color,name,ac):
    super().__init__(color,name)
    self.ac = ac
    
  def stats(self,milage):
    self.milage = milage
    print(f"Car ac is {self.ac} and milage is {self.milage} and its name is {self.name} and color is {self.color}")
    
car1 = car("red","nexon")
car1.milage()

car2 = lux("red", "nexon", "automatic")
car2.stats("100 kmpl")
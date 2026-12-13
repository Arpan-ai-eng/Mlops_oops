# <-------------------------------------------> single inheritance
# class parent:
#   def __init__(self,name):
#     self.name  = name 
    
#   def greet(self):
#     print(f"parents have a child named {self.name}")

# class child(parent):
#   def gree(self):
#     print(f"parent have child named {self.name}")
    
# # parent1 = parent("Nilisha")
# # parent1.greet()

# child1 = child("Nili")
# child1.gree()
# child1.greet()

# <-------------------------------------------> single inheritance

# <-------------------------------------------> multi level inheritance
# class A:
#   def __init__(self,name):
#     self.name = name
#   def telling(self):
#     print(f"Grandpa tell the story to {self.name}")
    
# class parent(A):
#   def work(self):
#     print(f"{self.name} is the only child of his parents ")
    
# class child(parent):
#   def play(self):
#     print(f"{self.name} is playing")
    
# child1 = child("kishor")
# child1.telling()
# child1.work()
# child1.play()
# <-------------------------------------------> multi level inheritance

# <-------------------------------------------> hierarchial inheritance
# class A:
#   def __init__(self,name):
#     self.name = name
#   def telling(self):
#     print(f"Grandpa tell the story to {self.name}")
    
# class child1(A):
#   def play(self):
#     print(f"{self.name} is playing")
    
# class child2(A):
#   def play(self):
#     print(f"{self.name} is playing")
    
# child_1 = child1("kishor")
# child_2 = child2("radha")

# child_1.telling()
# child_1.play()

# child_2.telling()
# child_2.play()

# <-------------------------------------------> hierarchial inheritance

# <-------------------------------------------> multiple inheritance(diamond shape)
class A:
  def __init__(self,name):
    self.name = name
  def greet(self):
    print(f"Grandpa tell the story to {self.name}")
    
class B(A):
  def greet(self):
    print(f"{self.name} is playing with B")
    super().greet()
    
class C(A):
  def greet(self):
    print(f"{self.name} is playing with C")
    super().greet()
    
class D(B,C):
  def greet(self):
    print(f"{self.name} is playing with D")
    super().greet()
    
d = D("Rishi") # her s is getting name from the cinstructor not from b and c
d.greet()
# <-------------------------------------------> multiple inheritance(diamond shape)

from oops_proj import chatbook

user1 = chatbook()

# calling methods ( method is a funtion written under a class) 
# user1.signin()
# print(user1._chatbook__name) # encapsulation if we have put the self inside private 

print(user1.get_name())
user1.set_name("arpan") # set name 
print(user1.get_name()) # get name 
# dunder methods 
# def __init__(self) is also a dunder method used to make constructor
# jjo bhi object ho class ka wo self object hi kehte hai (dono ka address is also same)
# baar baar diff obj se baar baar id bhi change hogaa
# encapsulation is used to hide some methods 

# using static
print(user1.id)
chatbook.set_id(10)
user2 = chatbook()
print(user2.id)
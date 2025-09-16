import random 

name = input("Enter your name:")
massage ="abcdefghijklmnopqrstuvwxyz"
length = 10 
for a in range(length):
    name += random.choice(massage)
print(f"{random.choice(massage)}{name}{random.choice(massage)}")

# print(name)




  

#argument in python 
# #positional arugument 
# def profile(name,age):
#     print("name ;",age)
#     print("age ;", age)
#     print(name,age)

# #profile("aditya",24)
# profile(24,"aditya") #jis sequnce me de rha h usi ko print karwta h uss posiotional arugument 


# #default argument 
# def profile(name,age,alive="yes"):
#     print("name;", name)
#     print("age;", age )
#     print("alive;", alive)
#     print(name,age,alive)

# profile("kirti",110,"no")

#keyword arugment 
# def profile(name,age):
#      print("name ;",age)
#      print("age ;", age)
#      print(name,age)
    
# profile(age=24,name="aditya")

#4.multiple arugment 
# def add(*num):  #num is tuple 
#     print(num)
    

# add(5,10,20)

# def add(*num):  
#     sum=0
#     for i in num:
#         sum+=i
#     print(sum)
    

# add(1,2,3,4,5)

#multiple keyword arguments(**kwargs)
def profile(**data):
    for i in data:
     print(data[i])

profile(name="kirti",age=20,phone="7489864521")



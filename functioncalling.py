#def update(value): #call  by value
#    #value=10
#   v = "hii" # not update yet this is call by value (sting use kri h abhi vo immutable he )
#    print(value)

#v=5
#update(v) # main m bhi 10 print homa tha hua ni 
#print(v) 

#now list use #call by refrence 
def update(lst):
    lst[0]=21  

lst = [10,20,30,40,50]
update(lst)
print(lst)
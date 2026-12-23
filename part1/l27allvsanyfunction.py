# => all(iterable)
# Note : Non-zero numbers , non-empty , True
# Note : (falsy) : 0 , none , False  

# => all(iterable)
# Note (truthy) : at least one element it truthy 



# => List 

# boolists = [True,True,True]
# print(all(boolists)) # True 
# print(any(boolists)) # True 

# boolists = [True,False,True]
# print(all(boolists)) # False 
# print(any(boolists)) # True 

# numlists = [1,2,3,4,5]
# print(all(numlists)) # True
# print(any(numlists)) # True 

# numlists = [1,2,0,4,5]
# print(all(numlists)) # False 
# print(any(numlists)) # True 

# emptylist = []
# print(all(emptylist)) # True 
# print(any(emptylist)) # True 


# => Tuple

# booltuple = (True,True,True)
# print(all(booltuple)) # True 
# print(any(booltuple)) # True 

# => Set 

# numset = {1,2,3,4,0}
# print(all(numset)) # True
# print(any(numset)) # True

# => Dictionary 

# colordict = {1:'red',2:'green',3:'blue'}
# print(all(colordict)) # True 
# print(any(colordict)) # True 

# colordict = {1:'red',0:'green',3:"blue"}
# print(all(colordict)) # False
# print(any(colordict)) # True



#= using Cases

# stringlists = ["red","green","blue"]
# print(all(stringlists)) # True
# print(any(stringlists)) # True

# stringlists = ["red","","blue"]
# print(all(stringlists)) # False
# print(any(stringlists)) # True

#= check all numbers are positive

# numlists = [10,20,30,40,50]

# checkposit = all(num > 0 for num in numlists) 
# print(checkposit) # True
# checkposit = any(num > 0 for num in numlists) 
# print(checkposit) # True

# numlists = [10,-20,30,40,50]

# checkposit = all(num > 0 for num in numlists) 
# print(checkposit) # False

# checkposit = any(num > 0 for num in numlists) 
# print(checkposit) # True


# => Validate a list of conditions 

requiredfields = ["username","email","password"]

users = {
    "username":"su su",
    "email" : "susu@gmail.com",
    "password" : "123456789"
}


getresult = all(field in users and users[field] for field in requiredfields) # all([True,True,True]) = True
print(getresult) # True


# = Explaination 
# 'username' in users = True 
# users['username'] = su su (truthy) = True



requiredfields = ["username","email","password"]

users = {
    "username":"su su",
    "email" : "",
    "password" : "123456789"
}


getresult = all(field in users and users[field] for field in requiredfields) # all([True,False,True]) = False
print(getresult) # False



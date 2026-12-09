name = "aung kyaw"
print(name)
print(name[0]) # a 
print(name[3]) # g
print(name[-1]) # w 
print(name[-2]) # a 
print(name[-8]) # u 

# start:end:step 
print(name[0:1]) # a
print(name[0:2]) # au
print(name[0:3]) # aun
print(name[0:4]) # aung

print(name[1:4]) # ung 
print(name[1:7]) # ung ky
print(name[0:9]) # aung kyaw

print(name[0:9:1]) # aung kyaw
print(name[0:9:2]) # an yw
print(name[0:9:3]) # agy

fullname = name # aung kyaw
fullname = name[:] # aung kyaw
fullname = name[0:4] # aung
fullname = name[::-1] # wayk gnua

print(fullname) 

getlength = len(name)
print(getlength) # 9

text = "hello friend"
print(text.upper()) # HELLO FRIEND

print(text.capitalize()) # Hellow friend
print(text.title()) # Hellow Friend

task = "HAVE TO GO"
print(task.lower()) # have to go
print(task.casefold()) # have to go

todo = "Have To Shop"
print(todo.swapcase()) # hAVE tO sHOP

hifi = "   hello friend   "
print(hifi) #   hello friend   
print(hifi.strip()) # hello friend
print(hifi.lstrip()) # hello friend
print(hifi.rstrip()) #    hello friend   

greet = "hello friend"
print(greet.replace("friend","sir")) # hello sir
print(greet.replace("Friend","sir")) # hello friend

print(greet.startswith("h")) # True
print(greet.startswith("he")) # True
print(greet.startswith("H")) # False
print(greet.startswith("He")) # False

print(greet.endswith("nd")) # True
print(greet.endswith("friend")) # True
print(greet.endswith("Friend")) # False

mobile = "OPPO"
print(mobile.isupper()) # True 
print(mobile.islower()) # False 

num1 = 518
num2 = "1500"
num3 = "ten"

# print(num1.isdigit()) # error cuz of isdigit() can check only for string 
print(str(num1).isdigit())  # True
print(num2.isdigit()) # True 
print(num3.isdigit()) # False 

print(num2.isalpha()) # False 
print(num3.isalpha()) # True 

print(num2.isnumeric()) # False 
print(num3.isnumeric()) # True 

print(num2.isalnum()) # True
print(num3.isalnum()) # True

num4 = "number ten"
num5 = "hay!"
print(num4.isalnum()) # False (cuz of space)
print(num5.isalnum()) # False (cuz of !)


middlename = " "
print(middlename.isspace())

nickname = "Aung Moe"
print(nickname.isspace()) # False
print(nickname.istitle()) # True

sayhi = "Hi My Friend"
print(sayhi.split()) 

color = "red,green,blue,white,black"
print(color.rsplit())

sayhello = "Hello\nFriend"
print(sayhello.splitlines())

sayhifi = "Hello Friend Mr.Maung"
print(sayhifi.partition(" ")) # ('Hello','','Friend Mr.Maung')  
print(sayhifi.partition(".")) # ('Hello Friend Mr','.','Maung')

post = "Read"
print(post.ljust(10,'-')) # Read------
print(post.rjust(10,'-')) # ------Read
print(post.center(10,'-')) # ---Read---

city = "Hello {}"
print(city.format("Mandalay"))

country = "Hello {} {}"
print(country.format("Mandalay","Myanmar"))

#dictionary 
student = {"name":"Su Su"}
sayname = "Dear, {name}"
print(sayname.format_map(student)) # Dear Su Su 

print("Hello my {}. are you {}!".format("friend","Aung Aung")) 

val1 = "sister"
val2 = "Su Su"
print("Hello my {}. are you {}!".format(val1,val2)) # Hello my sister are you Su Su!



message = "Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since 1966,"

countoflorem = message.count("Lorem")
print(countoflorem) # 2 

countoflorem = message.count("text")
print(countoflorem) # 2 
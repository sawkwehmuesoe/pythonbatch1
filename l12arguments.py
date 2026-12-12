# =>Type  of Argument in Python 
# Positional Arguments 
# Keyword Arguments 
# Default Arguments 
# Variable-length Arguments  (*args)    (Non-keyword Variable Argument)
# Variable-length Arguments (**kwargs)  (keyword Variable Argument)

# Positional Arguments 

def greet(name,age):
    print(f"Hello friend ! my name is {name} , i am {age} years old.")

greet("Su Su",23) # Hello friend ! my name is Su Su , i am 23 years old.
greet(23,"Nu Nu") # Hello friend ! my name is 23 , i am Nu Nu years old.


# Keyword Arguments 

def hifi(name,age):
    print(f"Hello friend ! my name is {name} , i am {age} years old.")

hifi(name="Min Min",age=25) # Hello friend ! my name is Min Min , i am 25 years old.
hifi(age=25,name="Min Min") # Hello friend ! my name is Min Min , i am 25 years old.



# Default Arguments 

def hime(name,age=18):
    print(f"Hello friend ! my name is {name} , i am {age} years old.")

hime(name="Yamin") # Hello friend ! my name is Yamin , i am 18 years old.
hime("Thuzar",20) # Hello friend ! my name is Thuzar , i am 20 years old.


# Variable-length Arguments  (*args)    (Non-keyword Variable Argument)

def boys(*args):
    print(args)

boys("aung aung") # ('aung aung',)
boys("aung aung","kyaw kyaw") # ('aung aung', 'kyaw kyaw')
boys("aung aung","kyaw kyaw","zaw zaw") # ('aung aung', 'kyaw kyaw', 'zaw zaw')
boys("aung aung","kyaw kyaw","zaw zaw","htun htun") # ('aung aung', 'kyaw kyaw', 'zaw zaw', 'htun htun')
# boys("aung aung",args="kyaw kyaw") # error when including Keyword Argument 


def sumresults(*numbers):
    total = sum(numbers)
    print(f"Sum result is = {total}")

sumresults(1,2,3) # Sum result is = 6
sumresults(10,20,30,40,50) # Sum result is = 150 


def myfunone(num,*nums):
    print(num)  # 1
    print(nums) # (2, 3, 4, 5)


myfunone(1,2,3,4,5)

# ERROR 

# def myfuntwo(*nums,num):
#     print(num)
#     print(nums) 
# myfuntwo(1,2,3,4,5)

# Variable-length Arguments (**kwargs)  (keyword Variable Argument)


def presoninfos(**kwargs):
    for key,value in kwargs.items():
        print(f"{key} = {value}")

presoninfos(name="Thuzar",age=25,city="Mandalay")
presoninfos(name="Kaung Kaung",professional="Engineer",city="Yangon")


# Exercise (Combining Different Type of Arguments)

def emailsender(address,*messages,**files):
    print(f"Address = {address}")
    if messages:
        for message in messages: 
            print(f"Message = {message}")
    if files:
        for key,value in files.items():
            print(f"{key} = {value}")


emailsender("dataland@gmail.com","Hello admin","i want to request vdo record",lesson="Python",classdate="25/Nov/2025")


def studentinfos(name,age=18,*hobbies,**infos):
    print(f"Name = {name}")
    print(f"Age = {age}")
    if hobbies:
        for hobbie in hobbies: 
            print(f"Message = {hobbie}")
    if infos:
        for key,value in infos.items():
            print(f"{key} = {value}")

studentinfos("Nandar")
studentinfos("Maung Maung",25)
studentinfos("Aung Kyaw",25,'reading',"travelling")
studentinfos("Aung Kyaw",25,'reading',"travelling",city="Bago",profession="Engineer")






def staffinfos(name,age=18,*hobbies,**infos):
    print(f"Name = {name}")
    print(f"Age = {age}")
    if hobbies:
        # print(f"Hobbies = {hobbies}") # Hobbies = ('reading', 'travelling')
        print(f"Hobbies = {','.join(hobbies)}") #  reading,travelling
    if infos:
        for key,value in infos.items():
            print(f"{key} = {value}")

staffinfos("Yu Nandar",30,'reading',"travelling",city="Bago",profession="Engineer")


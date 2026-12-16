if True:
    print("Yes")
else: 
    print("No")


if False:
    print("Yes")
else: 
    print("No")

if 5 == 5:
    print("Yes")
else:
    print("No")

if 5 == 3: # must be one space 5 == 5
    print("Yes")
else:
    print("No")

if 5 != 5:
    print("Yes")
else:
    print("No")

if 5 > 5:
    print("Yes")
else:
    print("No")

if 5 >= 5:
    print("Yes")
else:
    print("No")

if 5 < 1:
    print("Yes")
else:
    print("No")

if 5 < 5:
    print("Yes")
else:
    print("No")

if 5 <= 5:
    print("Yes")
else:
    print("No") 

a = [10,20,30]
b = a
c = [1000,2000,3000] 

print(a is b) # True
print(a is c) # False
print(a is not c) # True


x = [10,20,30,40,50]
print(20 in x) # True
print(5 in x) # False

print("o" not in "orange")

print("e" in "student")

girls = ["su su","yu yu","nu nu"] 
print("yu yu" in girls) # True
print("Yu Yu" in girls) # False 
print("yu" in girls) # False 

# => isinstance(val,type)

if isinstance("Hello",str):
    print("Yes")
else:
    print("No")

if isinstance(5,int):
    print("Yes")
else:
    print("No")

if isinstance(5.67,float):
    print("Yes")
else:
    print("No")

if isinstance(False,float):
    print("Yes")
else:
    print("No")

if isinstance(["su su"],list):
    print("Yes")
else:
    print("No")

print(type({"name":"susu"})) # <class 'dict'>

if isinstance({"name":"nu nu"},dict):
    print("Yes")
else:
    print("No")


def sayname():
    print("Hello Aung Aung") 

sayname()
sayname()



# Nested if Statement 

initnum = 25 

if initnum > 0:
    print('The Init Number is positive')
    if initnum % 2 == 0:
        print("The Init Number is even")
    else: 
        print("The Init Number is odd")
else: 
    print("The Init Number is not positive") 


# Ternary conditional operator 
# true if condition else false 

initidx = 10 
result = "Positive Idx" if initidx > 0 else "Negative Idx"
print(result)

result = "Even Idx" if initidx % 2 == 0 else "Odd Idx"
print(result) # Even Idx 

gamestatus = False 
color = "Green Color" if gamestatus == True else "Red color"
print(color) # Red Color


# => and or not 

username = "aungaung"
password = "12345"

inputuser = input("Enter username = ")
inputpass = input("Enter password = ")

# if username == inputuser and password == inputpass:
#     print("Welcome Admin")
# else:
#     print("Try Again")

# if username == inputuser or password == inputpass:
#     print("Welcome Admin")
# else:
#     print("Try Again")

hascar = False 
result = not hascar 
print(f"result is = {result}") # result is = True


#Comparison Operators 
# == Equal 
# != Not Equal  
# > Greater Than
# < Less Than 
# >= Greater Than or Equal To 
# <= Less Than or Equal To 
# is, is not  Identity Operator 
# in , not in Membership Operator


# Function 

# 1. Simple Function with No Parameters 
# 2. Function with Parameter 
#     (i) Single Parameter Function 
#     (ii) Multi Parameter Function 
# 3. Function with a Return Value 
# 4. Function with multi a Return Value 
# 5. Function with multi Return Values 
# 6. Lambda Function (Anonymous Function)


#Logical Operators 

# and 
# or 
# not 

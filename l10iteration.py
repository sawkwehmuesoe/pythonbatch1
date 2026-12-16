# => for in loop 
# Iteration a list 

colors = ["red","green","blue"]

for color in colors:
    print(color)


# Iteration a string  

message = "Hello World"
print(len(message)) # 11

for msg in message:
    print(msg)


# Iteration a dictionary 

students = {"name":"Su Su","age":20,"city":"Mandalay"}
print(students)
print(students.items()) # dict_items([('name', 'Su Su'), ('age', 20), ('city', 'Mandalay')]) 

for key in students: 
    print(key,students[key])


for key,value in students.items():
    print(key,"=",value) 


# range() in for in loop  

for x in range(10):
    print(x)

print(f"Outside x value is {x}")

for y in range(1,5):
    print(y) # 1 to 4

print(f"Outside y value is {y}") # 4

for p in range(1,10,2):
    print(p) # 1 3 5 7 9 

print(f"Outside p value is {p}") # 9


#=> break and continue  

for i in range(10):
    if i == 5 :
        break
    print(i) # 4

print(f"Outside i value is {i}") # 5

for q in range(10):
    if q == 5 :
        continue  # Skip number 5
    print(q) # 9

print(f"Outside q value is {q}") # 9

for j in range(10):
    if j % 2 == 0 :
        continue  # Skip even number 
    print(j) # 1 3 4 5 7 9

print(f"Outside j value is {j}") # 1 3 4 5 7 9


# Nested Loops 

staffs = [
    ["aung aung","kyaw kyaw","zaw zaw"],
    ["su su","nu nu","yu yu"],
    ["thidar","nilar","muyar"]
]

# for staff in staffs:
#     for people in staff:
#         print(people,end=" ")

for staff in staffs:
    for people in staff:
        print(people,end=" ") 
    print()

# => while loop 

idx = 0 

while idx < 10 :
    print(f"Index : {idx}") # 0 to 9
    idx += 1

print(f"Outside idx value is {idx}") # 10 


count = 0

while count < 10: 
    count += 1 
    print(f"Index : {count}") # 1 to 10


print(f"Outside idx value is {count}") # Outside idx value is 10


paints = ["red","green","blue"]
print(paints)
print(enumerate(paints)) # <enumerate object at 0x000001CB9B651580>

for index,paint in enumerate(paints):
    print(index,paint)

# 0 red
# 1 green
# 2 blue

index = 0

while index < len(paints):
    print(paints[index])
    index += 1 


# => break continue 

while True:
    username = input("Enter username = ")
    if(username == "aungaung"):
        break
    else:
        continue 

# => and not 

initnum = False 

while not initnum:
    luckynum = input("Enter your lucky number = ")
    if(luckynum.isdigit() and int(luckynum) > 0):
        initnum = True 
        print(f"Your lucky number is {luckynum}")
    else:
        print("Invalid Number")

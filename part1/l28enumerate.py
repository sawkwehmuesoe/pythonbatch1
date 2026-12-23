# enumerate()

colors = ["red","green","blue"]

for color in colors:
    print(color) # red green blue


for index,color in enumerate(colors):
    print(index,color) # 0 red  1 green  2 blue


numbers = [10,20,30,40,50]

for idx,value in enumerate(numbers):
    numbers[idx] = value*2

print(numbers) # [20, 40, 60, 80, 100]


colors = ["red","green","blue","black","white"]

for idx,colors in enumerate(colors):
    if color == "black":
        print(f"black color is exists.")


# = custom start index 

for index,color in enumerate(colors,start=10):
    print(f"Index {index} : {color}") # start from index 10


message = "Hello World"

for index,msg in enumerate(message):
    print(index,msg)


colours = ["Red","Green","Blue"]

colourlist = list(enumerate(colours,100)) 

print(colourlist) # [(100, 'Red'), (101, 'Green'), (102, 'Blue')]

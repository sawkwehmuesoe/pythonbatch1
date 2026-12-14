# => Data Collections (Module Containers)

# => counter (from collections module)

from collections import Counter 

getcounts = Counter("Hello World")
print(getcounts) # Counter({'l': 3, 'o': 2, 'H': 1, 'e': 1, ' ': 1, 'W': 1, 'r': 1, 'd': 1})


# => Queues (from collections module) 

from collections import deque 

qpersons = deque(["Su Su","Nu Nu","Yu Yu"]) 


qpersons.append("Tun Tun")
qpersons.appendleft("Sai Sai")

for person in qpersons:
    print(person)


# Removing elements 
qpersons.pop() # Remove from right end
qpersons.popleft() # Remove from lef start


for person in qpersons:
    print(person) 


# => defualtdict (from collections module)

from collections import defaultdict

items = defaultdict(list)

items["fruits"].append("apple")
items["fruits"].append("mango")
items["fruits"].append("banana")
items["colors"].append("orange")

print(items["fruits"]) # ['apple', 'mango', 'banana']
print(items["colors"]) # ['orange']
print(items["candy"]) # []


numitems = defaultdict(int) 


numitems["val"] += 1 

print(numitems) #defaultdict(<class 'int'>, {'val': 1})
print(numitems["val"])  # 1
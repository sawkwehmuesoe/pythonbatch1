import json 
import os


# => Reading JSON from a string (loads)


jsonstring = '{"name":"Hsu Myat Noe","age":18,"isstudent":true}'

datas = json.loads(jsonstring)

print(datas) # {'name': 'Hsu Myat Noe', 'age': 18, 'isstudent': True}
print(datas["name"]) # Hsu Myat Noe
print(datas["age"]) # 18 

# => Reading a simple JSON file (load)

def readjson(filename):
    with open(filename) as file:
        datas = json.load(file)
    return datas 

getsimplejson = readjson("files/file8.json")

print(getsimplejson) # {'name': 'Honey Myat Noe', 'age': 26, 'isstudent': False, 'hascar': True, 'hobbies': ['reading', 'travelling']}
print(getsimplejson["name"]) # Honey Myat Noe
print(getsimplejson["age"]) # 26
print(getsimplejson["hobbies"][0]) # reading
print(getsimplejson["hobbies"][1]) # travelling



# => Reading a JSON Array file (load for json format)

getarrayjsons = readjson('files/file9.json')

print(getarrayjsons)

for getarrayjson in getarrayjsons:
    print(f"Name : {getarrayjson['name']} , Age : {getarrayjson['age']}")



# => Reading a complex JSON file (load for json format)


getcomplexjsons = readjson("./files/file10.json")

print(getcomplexjsons)
print(getcomplexjsons["company"])

getproduct = getcomplexjsons["product"]

print(getproduct)
print(getproduct[0]["name"])
print(getproduct[1]["price"])


# => Error Handling (check file exist or not)


try:
    with open("files/file10.json","r") as file:
        datas = json.load(file)
except FileNotFoundError as e:
    print("Error: File not found.", str(e))
except json.JSONDecodeError as e:
    print("Error: Invalid JSON format!", str(e))
else:
    print(datas)


getfile = 'files/file10.json'

if not os.path.isfile(getfile):
    print(f"Error: File {getfile} does not exists.")
else: 
    with open(getfile,'r') as file:
        datas = json.load(file)
        print(datas)



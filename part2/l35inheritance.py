# Parent Class 

class Vehicle:
    def __init__(self,brand):
        self.brand = brand

    def power(self):
        return "Petrol"

#Subclass (inherit from Vehicle)

class EV(Vehicle):
    def power(self): # Overriding parent method 
        return "Battery"


carObj = EV("Tesla")
print(carObj.brand) # Tesla
print(carObj.power()) # Battery


# => Using super()

# =exe1 
class Employee:
    def task(self):
        return "Frontend Development"

class Employer(Employee):
    def task(self):
        return super().task() + "and specialized frameworks."


jobObj = Employer()
print(jobObj.task()) # Frontend Developmentand specialized frameworks.

# =exe2 

class Person:
    def __init__(self,name,age):
        self.name = name 
        self.age = age 

    def detailinfo(self):
        return f"Person Name = {self.name}, Age = {self.age}"


class Student(Person):
    def __init__(self,name,age,subject):
        super().__init__(name,age)
        self.subject = subject 

    def detailinfo(self):
        originalinfo = super().detailinfo() 
        return f"{originalinfo}, Subject = {self.subject}" 

studentObj = Student("Myat Noe",20,"Computer Science")
print(studentObj.detailinfo()) # Person Name = Myat Noe, Age = 20, Subject = Computer Science
    
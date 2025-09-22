name = "Tyler" #This is a string (str)
age = 11 #This is an interger (int)
weight = 36.0 #This is a float (float)
student = True #this is a boolean (bool)

print(f"Name : {name}")
print("Data Type Of Name is", type(name))
print(" Age :", age)
print("Data Type Of Age is", type(age))
print("is_student :", student)
print(" Data Type of is_student is", type(student))
print("Weight :", weight)
print("Data Type of Weight is", type(weight))

print("\n After Type Casting....")
age = str(age)
print(age)
print("Data type  of age is", type(age))
weight =int(weight)
print(weight)
print("Data Type of Weight is", type(weight))

print
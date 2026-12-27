# Day 3: variables, data types, input and output
name = input("Enter your name: ")          # str
age = int(input("Enter your age: "))       # int
cgpa = float(input("Enter your CGPA: "))   # float
is_cse = True                              # bool

print("Name:", name, type(name))
print("Age:", age, type(age))
print("CGPA:", cgpa, type(cgpa))
print("CSE student:", is_cse, type(is_cse))

import sys

x = input("Enter something: ")

print("Data type:", type(x))
print("Memory address:", id(x))
print("Size in bytes:", sys.getsizeof(x))
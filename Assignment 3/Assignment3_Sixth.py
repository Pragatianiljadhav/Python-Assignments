import sys

A = int(input("Enter a value :"))

print("Data type:",type(A))
print("Memory address :",id(A))
print("Size in bytes:",sys.getsizeof(A))


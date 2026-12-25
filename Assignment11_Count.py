No = int(input("Enter number:"))
result = 0

while No > 0:
    result = result + 1
    No = No//10

print("Count of Digits:",result)
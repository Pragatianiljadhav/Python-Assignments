No = int(input("enter number:"))
result = 0

for i in range(1,No+1):
    if No % i == 0:
        result = result + 1

if result == 2:
    print("prime number")
else:
    print("not prime number")

    
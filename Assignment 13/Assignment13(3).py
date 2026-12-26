No = int(input("Enter number : "))
Ans = 0

for i in range(1, No):
    if No % i == 0:
        Ans = Ans + i

if Ans ==  No:
    print("Perfect Number")
else:
    print("Not Perfect Number")
 
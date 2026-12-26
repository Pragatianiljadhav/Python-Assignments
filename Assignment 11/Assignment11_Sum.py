No = int(input("Enter number:"))
sum = 0

while No > 0:
    Ans = No % 10
    sum = sum + Ans
    No = No // 10

print("Sum of Digits :",sum)
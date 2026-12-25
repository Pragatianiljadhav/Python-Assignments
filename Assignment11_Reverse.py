No = int(input("Enter number:"))
rev = 0

while No > 0:
    Ans = No % 10
    rev = rev*10 + Ans
    No = No // 10

print("Reverse the number :",rev)
No = int(input("Enter number:"))
pal = No
rev = 0

while No > 0:
    Ans = No % 10
    rev = rev*10 + Ans
    No = No // 10

if pal == rev:
    print("Pallindrome")
else:
    print("Not Pallindrome")


def Check(No):
    return(No % 3 == 0 and No % 5 == 0)
       
Result = Check(15)

if(Result == True):
    print("It is divisiblle by 3 and 5 ")
else:
    print("It is not divisible by 3 and 5")

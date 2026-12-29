#MINIMUN NUMBER USING REDUCE 

from functools import reduce

Minimum = lambda x,y:x if x<y else y

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data :",Data)

    rData = reduce(Minimum, Data)

    print("Minimum Number :",rData)

    
if __name__ == "__main__":
    main()
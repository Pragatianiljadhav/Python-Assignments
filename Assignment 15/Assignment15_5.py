#MAXIMUM NUMBER USING REDUCE 

from functools import reduce

Maximum = lambda x,y:x if x>y else y

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data :",Data)

    rData = reduce(Maximum, Data)

    print("Maximum Number :",rData)

    
if __name__ == "__main__":
    main()
#ADDITION USING REDUCE

from functools import reduce

Addition = lambda x,y:x+y

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data :",Data)

    rData = reduce(Addition, Data)

    print("Addition of elements :",rData)

    
if __name__ == "__main__":
    main()
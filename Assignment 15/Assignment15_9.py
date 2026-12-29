#PRODUCT USING REDUCE

from functools import reduce

Product = lambda x,y:x*y

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data :",Data)

    rData = reduce(Product, Data)

    print("Product  :",rData)

    
if __name__ == "__main__":
    main()
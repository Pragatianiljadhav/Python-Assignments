#COUNT OF EVEN NUMBERS USING FILTER

Even = lambda x : x % 2 == 0

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data :",Data)

    fData = len(list(filter(Even , Data)))

    print("Count Even Numbers :",fData)

    
if __name__ == "__main__":
    main()
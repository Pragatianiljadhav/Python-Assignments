#DIVISIBLE BY  BOTH 3 AND 5 USING FILTER  

No = lambda x : x % 3 == 0 and x % 5 == 0


def main():
    Data = [10,15,20,30,40,45,50,60]
    
    print("Input Data :",Data)

    FData = list(filter(No , Data))
    
    print("Divisible by both", FData)
    
    
if __name__ == "__main__":
    main()
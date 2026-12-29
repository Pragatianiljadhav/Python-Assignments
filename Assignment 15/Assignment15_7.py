#LENGTH (STRING) USING FILTER 

Length = lambda x : len(x)>5


def main():
    Data = ["four","first","three","Data","banana","orange"]
    
    print("Input Data :",Data)

    FData = list(filter(Length , Data))
    
    print("Greater than 5 String", FData)
    
    
if __name__ == "__main__":
    main()
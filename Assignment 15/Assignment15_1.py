#SQUARES OF EACH NUMBER USING MAP

Square = lambda No : (No * No)

def main():
    Data = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
    
    print("Input Data :",Data)

   
    MData = list(map(Square , Data))

    print("Squares of Each numbers:", MData)


if __name__ == "__main__":
    main()
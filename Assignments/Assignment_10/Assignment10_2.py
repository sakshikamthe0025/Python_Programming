def Display(No):

    sum = 0

    for i in range(1,No+1):
        sum = sum + i

    return sum

def main():

    Value = int(input("Enter the number :"))
    
    Ans =  Display(Value)

    print("Sum of natural number :",Ans)

if __name__ == "__main__":
    main()

def SumDigit(No):

    digit = 0
    sum = 0

    while(No != 0):
        digit = No % 10
        No = No // 10
        sum = sum + digit

    return sum
    

def main():

    Value = int(input("Enter the number :"))
    
    Ans = SumDigit(Value)

    print("Number of digits are :",Ans)

if __name__ == "__main__":
    main()

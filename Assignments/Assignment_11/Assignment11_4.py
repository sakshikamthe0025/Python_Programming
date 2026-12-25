def RevDigit(No):

    digit = 0
    rev = 0

    while(No != 0):
        digit = No % 10
        rev = (rev * 10) + digit
        No = No // 10

    return rev
    

def main():

    Value = int(input("Enter the number :"))
    
    Ans = RevDigit(Value)

    print("Number of digits are :",Ans)

if __name__ == "__main__":
    main()

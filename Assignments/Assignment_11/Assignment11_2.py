def CountDigit(No):

    digit = 0
    count = 0

    while(No != 0):
        digit = No % 10
        count = count + 1
        No = No // 10

    return count
    

def main():

    Value = int(input("Enter the number :"))
    
    Ans = CountDigit(Value)

    print("Number of digits are :",Ans)

if __name__ == "__main__":
    main()

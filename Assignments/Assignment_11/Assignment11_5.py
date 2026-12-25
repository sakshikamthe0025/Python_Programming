def Palindrome(No):

    digit = 0
    rev = 0

    temp = No

    while(No != 0):
        digit = No % 10
        rev = (rev * 10) + digit
        No = No // 10

    if(rev == temp):
        return True
    else:
        return False
    

def main():

    Value = int(input("Enter the number :"))
    
    Ans = Palindrome(Value)

    if(Ans == True):
        print("The number is palindrome")
    else:
        print("The number is not palindrome")

if __name__ == "__main__":
    main()

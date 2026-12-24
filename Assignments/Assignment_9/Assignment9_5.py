def Division(No):

    if((No % 3 == 0) and (No % 5 == 0)):
        return True
    else:
        return False

def main():

    Value = int(input("Enter the number :"))

    Ans = Division(Value)

    if(Ans == True):
        print("The number is divisible by 3 and 5")
    else:
        print("The number is not divisible by 3 and 5")

if __name__ == "__main__":
    main()

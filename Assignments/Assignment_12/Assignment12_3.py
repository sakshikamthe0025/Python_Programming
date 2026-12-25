def Addition(No1, No2):
    result = 0
    result = No1 + No2
    return result

def Subtraction(No1, No2):
    result = 0
    result = No1 - No2
    return result

def Multiplication(No1, No2):
    result = 1
    result = No1 * No2
    return result

def Division(No1, No2):
    result = 0
    result = No1 / No2
    return result


def main():

    Value1 = int(input("Enter the first number :"))
    Value2 = int(input("Enter the second number :"))

    Ans = Addition(Value1, Value2)
    print("Addition is :",Ans)

    Ans = Subtraction(Value1, Value2)
    print("Subtraction is :",Ans)

    Ans = Multiplication(Value1, Value2)
    print("Multiplication is :",Ans)

    Ans = Division(Value1, Value2)
    print("Division is :",Ans)

if __name__ == "__main__":
    main()
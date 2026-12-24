def Square(No):
    Result = No * No * No
    return Result
    
def main():

    Value = int(input("Enter the number :"))

    Ans = Square(Value)

    print("Cube is :",Ans)

if __name__ == "__main__":
    main()

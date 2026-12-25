def Binary(No):

    digit = 0
    while(No != 0):
        digit = No % 2
        print(digit, end="")
        No = No // 2


def main():

    Value = int(input("Enter the number :"))

    Binary(Value)

if __name__ == "__main__":
    main()

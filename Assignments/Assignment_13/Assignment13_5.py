def Grade(marks):

    if(marks >= 75):
        print("Distinction")
    elif(marks >= 60):
        print("First class")
    elif( marks >= 50):
        print("Second class")
    else:
        print("Fail")


def main():

    Value = int(input("Enter the marks :"))

    Grade(Value)

if __name__ == "__main__":
    main()

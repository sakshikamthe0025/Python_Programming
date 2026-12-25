def Perfect(No):

    count = 0

    for i in range(1, No):
        if No % i == 0:
            count = count + i

    if(count == No):
        print("It is perfect number")
    else:
        print("It is not a perfect number")



def main():

    Value = int(input("Enter the number :"))
    
    Perfect(Value)

if __name__ == "__main__":
    main()

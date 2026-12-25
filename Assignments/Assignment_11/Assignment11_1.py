def Prime(No):

    count = 0

    for i in range(1, No+1):
        if No % i == 0:
            count = count + 1

    if(count == 2):
        print("It is prime number")
    else:
        print("It is not a prime number")



def main():

    Value = int(input("Enter the number :"))
    
    Prime(Value)

if __name__ == "__main__":
    main()

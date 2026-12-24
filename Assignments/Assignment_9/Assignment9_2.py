def ChkGreater(No1,No2):
    if(No1>No2):
        return True
    else:
        return False

def main():

    Ans = ChkGreater(10,20)

    if(Ans == True):
        print("10 is greater")
    else:
        print("20 is greater")

if __name__ == "__main__":
    main()
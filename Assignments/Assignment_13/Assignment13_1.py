def RectArea(len,wid):
    result = 0
    result = len * wid
    return result


def main():

    length = int(input("Enter the length :"))
    width = int(input("Enter the width :"))
    
    Ans = RectArea(length, width)
    print("Area of rectangle is :",Ans)

if __name__ == "__main__":
    main()

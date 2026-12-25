def RectArea(radius, PI = 3.14):
    result = 0
    result = PI * radius * radius
    return result


def main():

    Value = int(input("Enter the Radius :"))

    Ans = RectArea(Value)
    print("Area of rectangle is :",Ans)

if __name__ == "__main__":
    main()

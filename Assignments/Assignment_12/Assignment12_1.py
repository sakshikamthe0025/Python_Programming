def Vowel(ch):

    if(ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u' or
       ch == 'A' or ch == 'E' or ch == 'I' or ch == 'O' or ch == 'U'):
        return True
    else:
        return False


def main():

    Value = input("Enter the character :")

    Ans = Vowel(Value)

    if(Ans == True):
        print("It is a vowel")
    else:
        print("It is a consonant")


if __name__ == "__main__":
    main()
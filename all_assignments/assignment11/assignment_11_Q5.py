def check_palindrome(value):
    original = value
    rev = 0
    while value > 0:
        digit = value % 10
        rev = (rev * 10) + digit
        value = value // 10

    if original == rev:
        print("Palindrome")
    else:
        print("Not a Palindrome")

def main():
    no = int(input("Enter a number: "))
    check_palindrome(no)

if __name__ == "__main__":
    main()
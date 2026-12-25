def reverse_number(value):
    rev = 0
    while value > 0:
        digit = value % 10
        rev = (rev * 10) + digit
        value = value // 10

    print(rev)

def main():
    no = int(input("Enter a number: "))
    reverse_number(no)

if __name__ == "__main__":
    main()
def sum_of_digits(value):
    total = 0
    while value > 0:
        digit = value % 10
        total = total + digit
        value = value // 10

    print(total)

def main():
    no = int(input("Enter a number: "))
    sum_of_digits(no)

if __name__ == "__main__":
    main()
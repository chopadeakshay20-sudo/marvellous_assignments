def count_digits(value):
    if value == 0:
        print(1)
        return

    count = 0
    while value > 0:
        value = value // 10
        count = count + 1

    print(count)

def main():
    no = int(input("Enter a number: "))
    count_digits(no)

if __name__ == "__main__":
    main()
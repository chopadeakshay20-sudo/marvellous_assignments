def print_binary(value):
    if value == 0:
        print(0)
        return

    binary = ""
    while value > 0:
        rem = value % 2
        binary = str(rem) + binary
        value = value // 2

    print(binary)

def main():
    no = int(input("Enter a number: "))
    print_binary(no)

if __name__ == "__main__":
    main()
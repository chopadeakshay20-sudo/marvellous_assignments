def check_prime(value):
    if value <= 1:
        print("Not a Prime Number")
        return

    for i in range(2, value):
        if value % i == 0:
            print("Not a Prime Number")
            return

    print("Prime Number")

def main():
    no = int(input("Enter a number: "))
    check_prime(no)


if __name__ =="__main__":
    main()
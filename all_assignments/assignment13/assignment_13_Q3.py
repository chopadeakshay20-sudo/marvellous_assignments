def check_perfect(value):
    total = 0
    for i in range(1, value):
        if value % i == 0:
            total = total + i

    if total == value and value > 0:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

def main():
    no = int(input("Enter a number: "))
    check_perfect(no)

if __name__ == "__main__":
    main()
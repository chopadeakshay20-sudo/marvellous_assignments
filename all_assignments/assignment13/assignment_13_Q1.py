def area_rectangle(length, width):
    area = length * width
    print("Area of rectangle:", area)

def main():
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    area_rectangle(l, w)

if __name__ == "__main__":
    main()
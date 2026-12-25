def display_grade(marks):
    if marks >= 75:
        print("Distinction")
    elif marks >= 60:
        print("First Class")
    elif marks >= 50:
        print("Second Class")
    else:
        print("Fail")

def main():
    m = float(input("Enter marks: "))
    display_grade(m)

if __name__ == "__main__":
    main()
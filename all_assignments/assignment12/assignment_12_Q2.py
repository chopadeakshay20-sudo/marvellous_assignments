def fact(no):
    lis = []
    for i in range(1,no+1):
        if no % i == 0:
            lis.append(i)
    print(lis)
        
def main():
    value=int(input("enter a number "))
    fact(value)
if __name__ =="__main__":
    main()

def arithamaics(no1,no2):
    add=no1+no2
    div=no1/no2
    sub=no1-no2
    multi=no1*no2
    print("addition is :",add,"subtraction is : ",sub,"divistion is : ",div,"multipication is : ",multi)
def main ():
    value1=int(input("enter no1 "))
    value2=int(input("enter no2 "))
    arithamaics(value1,value2)
if __name__ =="__main__":
    main()
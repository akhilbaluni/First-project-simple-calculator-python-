number1=float(input("enter number 1"))
number2=float(input("enter number 2"))
operation=input("enter operation, (+,-,*,/,//):")

if operation =="+":
    print(number1+number2)
elif operation =="-":
    print(number1-number2)
elif operation =="*":
    print(number1*number2)
elif operation =="/":
    print(number1/number2)
elif operation =="//":
    print(number1//number2)


else:
    print("error, only enter operation, (+,-,*,/,//)")





print('====Wellcome To A N R 3P SYSTEM Calculator====')
firstNum=(float(input("enter the fisrt number=")))
sign=input("enter the sign")
secondNum=(float(input("enter the Second number=")))
if sign == '+':
    print("The result is : " , firstNum + secondNum)
elif sign == '-':
    print("The result is : " ,firstNum - secondNum)
elif sign == '*':
    print("The result is : " ,firstNum * secondNum)
elif sign == '/':
       if secondNum != 0:
            print("The result is : " ,firstNum / secondNum)
       else:
            print("can't divide by 0")    
else:
     print('please Enter a valid sign') 
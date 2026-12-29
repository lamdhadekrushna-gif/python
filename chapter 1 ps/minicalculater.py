# mini calculator project

a = int(input("enter the 1st number: "))
b = int(input("enter the second number : "))
op =int(input ("enter opterater (+,-,*,/,**):"))

if op =='+':
    print(a+b)
elif op =='-': 
    print(a-b)
elif op =='*':
    print(a*b)
elif op =='/':
    print(a/b)
elif op == '**':
    print(a**b)
else:
    print("invalid operator")
num = int(input("Enter a number: "))
if num>=10 and num<=99:
    if num%10==num//10:
        print('tens equal ones')
    else:
        print('tens not equal ones')
else:
    print('number should be between 10 and 99')
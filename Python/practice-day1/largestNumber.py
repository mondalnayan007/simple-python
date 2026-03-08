
num1  = int(input('Enter your first number :'))

num2  = int(input('Enter your second number :'))

num3  = int(input('Enter your third number :'))


if num1 > num2 and num1 > num3 : 
    print(num1 ,'Is Largest')

elif num2 > num1 and num2 > num3 :
    print(num2, 'Is Largest')

elif num1 == num2 == num3 :
    print('All numbers are Equal')

else: 
    print(num3, 'Is Largest')



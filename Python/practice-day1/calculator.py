

num1 = float(input('Enter First number : '))
num2 = float(input('Enter Second Number : '))

option = input('Enter operation : ')

if option == '+': 
    print(num1 + num2)

elif option == '-':
    print(num1 - num2)

elif option == '*':
    print(num1 * num2)

elif option == '/':
    print(num1 / num2)

elif option == '//':
    print(num1 // num2)

elif option == '**':
    print(num1 ** num2)

else: 
    print('Invalid Option')
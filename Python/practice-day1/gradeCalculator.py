
mark = int (input('Enter Your mark : '))

if mark > 100 :
    print('Ínvalid Marks')

elif mark >= 80  :
    print('You got A+')

elif mark >= 70 :
    print('You got A')

elif mark >= 60 :
    print('You got B')

elif mark >= 50 :
    print('You got C')

elif mark >= 0 :
    print('Try Again')

else:
    print('Ínvalid Marks')
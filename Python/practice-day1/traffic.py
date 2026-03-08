
color = (input('Enter light color(red,yellow,green) :'))
signal = color.lower()
if signal == 'red':
    print('Stop')

elif signal == 'yellow':
    print('Ready')

elif signal == 'green':
    print('Go')

else:
    print('Invalid Signal')
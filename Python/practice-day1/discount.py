price = int(input('Enter your price :'))

discount  = int(input('Enter your discount :'))
last_price = price - price*(discount/100)

print(last_price)
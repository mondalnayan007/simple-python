
"""unit = int( input('Enter your unit :'))

if unit <= 100 : 
    print('Total bill =' , unit*5)

elif unit > 100 :
    nunit = unit - 100 
    bill = 100 * 5 + nunit * 7
    print (bill)"""

unit = int(input("Enter electricity units: "))

if unit >= 0 and unit <= 100:
    bill = unit * 5
    print("Total bill:", bill, "taka")

elif unit >= 101 and unit <= 200:
    bill = unit * 7
    print("Total bill:", bill, "taka")

elif unit >= 201:
    bill = unit * 10
    print("Total bill:", bill, "taka")

else:
    print("Invalid unit")


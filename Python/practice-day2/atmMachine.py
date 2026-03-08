balance = 50000

print( "-----------Wellcome to your account--------")

print('Available Balance : ', balance)

choice = input("Enter Your Choice (Deposit/Withdraw) : ").lower()

if choice == 'withdraw':
    withdraw = int(input("Enter Withdraw Amount :"))
    if withdraw <= 0 :
        print("Invalid Amount")

    elif balance < withdraw:
        print("Insufficient Balance")

    else :
        newbalance = balance - withdraw
        print("Withdraw Successfull")
        print("Remaining Balance :" ,newbalance)

elif choice == 'deposit':
    deposit = int(input("Enter deposit Amount :"))
    if deposit <= 0 :
        print("Invalid Amount")
    else:
        totalbalance = balance + deposit
        print("Deposit Successful !!!!!!")
        print("Total Balance : ", totalbalance)

else: 
    print("Invalid Choice")






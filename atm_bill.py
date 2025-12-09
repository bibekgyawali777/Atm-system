

total_balance = 10000

withdraw_amount = int(input("enter how much amount do you want to withdraw : "))

if withdraw_amount > 0 :
    if withdraw_amount % 100 == 0:
        if total_balance > withdraw_amount :
            print("you have widthdraw sucessfully", withdraw_amount)
        else:
            print("insufficient balance")
    else:
        print("please, enter multiplication of 100")
else:
    print("invalid amount")

        


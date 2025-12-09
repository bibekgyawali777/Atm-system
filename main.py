
bill_amount = float(input("enter your total bill amount : "))
if bill_amount >= 1000 and bill_amount<= 2000 :

    discount_amount = bill_amount * 10/100

    print("you will get discount", discount_amount)
    
    final_amount= bill_amount - discount_amount

    print("total amount after discount : ",final_amount)

elif bill_amount >2000 and bill_amount < 3000:
       print("you will get 20% discount")
    
elif bill_amount >= 5000:
     print("you will get 25% discount")

else :

    print("you will not get discount") 

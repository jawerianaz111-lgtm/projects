# Expense Tracker Project

expenseslist = [] #list of all expenses in form of dictionary
print("Welcome to Expense Tracker : Kharcha kam kia kro")

while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. Veiw All Expenses")
    print("3. Veiw Total Kharcha")
    print("4. Exit")

    choice=int(input("Please Enter Your Choice:"))

#Add Expense
    if(choice==1):
        date=input("kis date pr kharcha kia tha?: ")
        category=input("kis type ka kharcha kia tha?(food,travel,makeup,books): ")
        description=input("add more details: ")
        amount=float(input("Enter the amount: "))

        expenses={
            "date":date,
            "category":category,
            "description":description,
            "amount":amount
        }

        expenseslist.append(expenses)
        print(" \n Done bro.Expenses added successfully")
#2. VIEW ALL EXPENSES:
    elif(choice==2):
        if(len(expenseslist)==0):
            print("NO Expenses addad .Go and do expenses.")
        else:
            print("====ye hy apka sara expenses====")
            count= 1
            for eachkharcha in expenseslist:
                print(f"kharcha number {count}->{eachkharcha["date"]},{eachkharcha["category"]},{eachkharcha["amount"]}")
                count=count+1

#3. VIEW TOTAL SPENDING
    elif(choice==3):
        total=0
        for eachkharcha in expenseslist:
            total=total+eachkharcha["amount"]

        print("\n total kharcha =",total)

#4. EXIT

    elif(choice==4):
        print("THANK YOU , for using our system")
        break
    else:
        print("INVALID CHOICE. TRY AGAIN")




    
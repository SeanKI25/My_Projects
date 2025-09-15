usc=''
pinans=12345

while usc!='\4':
    
    print("**************************************************")
    pin1=int(input("\nPlease Enter PIN\n"))
    print("**************************************************")
    if (pin1==pinans):
        usc=input("Please pick a choice\n(1. PIN Change\n2. Withdraw\n3. Cash Balance\n4. Exit\n")
    
        if usc=='1':
            uso=input("Do you want to change your PIN?(y/n)\n")
            if (uso=='y'):
                pin2=int(input("Enter new PIN: "))
                pin1=pin2
                print("Your new PIN number is: ", pin2)
                
        elif usc=='2':
            cb=1234.00
            print("Your cash balance is: ", cb)
            wda=input("How much do you want to withdraw?\n")
            wda_int=int(wda)
            cb=cb-wda_int
            print("Your cash balance after withdrawal: ", cb)
            
        elif usc=='3':
            cb=1234.00
            print("Your cash balance is: ", cb)
            
        elif usc=='4':
            print("OK. Goodbye!")
            break

    else:
        print("Invalid PIN! Please Try Again.")
            
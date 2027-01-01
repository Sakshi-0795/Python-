#ATM Withdrawl System
ATM_pin = int(input("Enter Your Pin: "))
if ATM_pin == 1519:
    withdrwal = int(input("Enter your Withdrwal Amount : "))
    if withdrwal <=10000:
        print("Withdrwal Sucessfully!")
    else:
        print("Sorry!Balance is insufficint")
else:
    print("ATM pin is wrong!")    
            
    
        
        
        
    
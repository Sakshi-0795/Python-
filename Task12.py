#Student Addmission System
name = input("Enter Your Name : ")
age = int(input("Enter Your Age : "))

if age >= 18:
    percentage = float(input("Enter your percentage : "))
    if percentage >= 60:
        
        print("Congratulations!!!Admission Granted")
    else:
        print("Sorry!!!Admission rejected")
else:
    print("Age criteria is not satisfied!")
    
print(name)
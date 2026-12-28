#Simple Intrest Calculator
name = input("Enter name")
principal_amount = int(input("Enter a pricipal Amount"))
Rate_of_intrest  = int(input("Enter a Rate of intrest"))
Time_in_Years = float(input("Enter a time"))

Simple_intrest = (principal_amount * Rate_of_intrest * Time_in_Years) / 100
Total_Amount = principal_amount + Simple_intrest

print("*-----*-----*-----*-----*-----*")
print("Name of Customer is : ",name)
print("Principal amount is : ",principal_amount)
print("Rate of intrest is : ",Rate_of_intrest)
print("Time Required in year : ",Time_in_Years)
print("Simple intrest is : ",Simple_intrest)
print("Total Amount is : ",Total_Amount)
print("*-----*-----*-----*-----*-----*")
Employee_name = input("Enter a Emlpoyee Name : ")
Salary = float(input("Enter a Basic Salary : "))
Bonus_Amount = int(input("Enter a Bonus Amount"))
Tax_Percentage = float(input("Enter a Tax Percentage"))

Gross_Salary = Salary + Bonus_Amount
Tax_Amount = Gross_Salary * (Tax_Percentage)/100
Net_Salary = Gross_Salary - Tax_Amount

print("-----*------Employee Salary Slip------*------")
print("The Name of Employee : ",Employee_name)
print("The Gross Salary is : ",Gross_Salary)
print("Tax Amount is : ",Tax_Amount)
print("Total Net Salary is : ",Net_Salary)
print("Thank Youu!!!Stay With us")



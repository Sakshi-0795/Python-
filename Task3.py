#Electricity bill Calculator
Customer_name = input("Enter a Customer name : ")
units_consumed = float(input("Units Consumed is : "))
Rate_per_unit = 5
Extra_charges = int(input("Enter a Extra Charges : "))

Electricity_Amount = units_consumed * Rate_per_unit
Total_Bill = Electricity_Amount + Extra_charges

print("*-----*-----*-----*-----*-----*-----*")
print("-----Electricity bill-----")
print("Customer name is : ",Customer_name)
print("Unit Consumed is : ",units_consumed)
print("Rate Per Unit is : ",Rate_per_unit)
print("Extra Charges is : ",Extra_charges)
print("Electricity Amount is : ",Electricity_Amount)
print("Total bill is : ",Total_Bill)
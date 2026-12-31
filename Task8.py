# Travel Expense Calculator
Traveler_Name = input("Enter a Name : ")
Ticket_Price = int(input("Enter a Price of Ticket : "))
Hotel_charges = int(input("Enter a Hotel Charges : "))
food_Expenses = int(input("Enter a Food Expense : "))
Other_Expense = int(input("Enter a Other Expense : "))

Total_Expense = Ticket_Price + Hotel_charges + food_Expenses + Other_Expense

print("*-----*-----Trvel Expense Calculator-----*-----*")
print("Traveler Name : ",Traveler_Name)
print("Ticket Price : ",Ticket_Price)
print("Hotel Charges : ",Hotel_charges)
print("Food Expense : ",food_Expenses)
print("Other Expense : ",Other_Expense)
print("Total Bill : ",Total_Expense)
print("*-----*-----*-----*-----*-----*-----*")
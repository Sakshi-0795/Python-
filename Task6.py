#Restaurant Bill Calculator 

Customer_name = input("Enter Customer name : ")
Food_item = input("Enter a Food Item : ")
Food_price = float(input("Price of that item : "))
Quantity = int(input("Enter a quantity : "))
GST = float(input("Enter a GST : "))

Total = Food_price * Quantity
GST_Amount =(Total * GST) / 100
final_bill = Total + GST_Amount

print("*-----*-----*--The Unique Restaurant--*-----*-----*")
print("Customer name : ",Customer_name)
print("Food Item : ",Food_item)
print("Price : ",Food_price)
print("Quantity : ",Quantity)
print("GST on Food Item : ",GST)
print("Total Amount : ",Total)
print("GST : ",GST_Amount)
print("Final Bill : ",final_bill)
print("Thnak Youu!!!Stay connected")

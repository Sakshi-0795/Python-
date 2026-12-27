#Shopping Bill Calculator
Customer_name = input("Enter a name Of Customer")
Product_name = input("Enter a Product")
Product_price = float(input("Product price is"))
Quantity = int(input("Quantity is : "))
Disscount = float(input("Percent of disscount"))


Total_amount = Product_price * Quantity
Disscount = (Total_amount * Disscount) / 100
final_amount = Total_amount - Disscount

print("*-----*-----*-----*-----*-----*")
print("Name of Customer is : ",Customer_name)
print("Product : ",Product_name)
print("Product Price : ",Product_price)
print("Quantity : ",Quantity)
print("Disscount percent : ",Disscount)
print("Total Amount is : ",Total_amount)
print("The Disscount Given to this product : ",Disscount)
print("Final Total amount is : ",final_amount)
print("Thanks for visit!!!")
print("*-----*-----*-----*-----*-----*")
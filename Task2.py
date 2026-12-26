#Student Marks Calculator
Student_name = input("Enter a name of Student")
print(Student_name)
Subject1 = float(input("Enter a marks of Subject 1 : "))
Subject2 = float(input("Enter a marks of Subject 2 : "))
Subject3 = float(input("Enter a marks of Subject 3 : "))
Subject4 = float(input("Enter a marks of Subject 4 : "))
Subject5 = float(input("Enter a marks of Subject 5 : "))

Total_matrks = Subject1 + Subject2 + Subject3 + Subject4 + Subject5
Percentage = (Total_matrks / 500) * 100


print("Total marks of Student is : ",Total_matrks)
print("The Percentage of Student got is : ",Percentage)



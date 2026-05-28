# This is a Rent Calculator 
Rent = int(input("Enter the Rent Amount : "))
Food = int(input("Enter the Amount spend on Food : "))
Unit = int(input("Enter the Unis : "))
Charge_per_unit = int(input("Enter the Charge per unit : "))
Persons = int(input("Enter the no of Persons : "))
Total_Bill = Unit*Charge_per_unit 
Output = ( Rent + Food + Total_Bill ) // Persons
print("The Amount each person have to pay is", Output )


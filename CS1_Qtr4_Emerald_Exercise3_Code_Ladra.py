#This is the original code of Dionne Jenice A. Ladra

#Input
num1 = float(input("Enter the first number:"))
num2 = float(input("Enter the second number:"))

#Process
sum = num1 + num2
difference = num1 - num2
product = num1 * num2
try:
    quotient = num1 / num2
except:
    quotient = "unidentified"
try:
    floorDivision = num1 // num2
except:
    floorDivision = "unidentified"
exponent = num1 ** num2
try:
    modulo = num1 % num2
except:
    modulo = "unidentified"

#Output
print("\n--- Results ---")
print("Sum:", sum)
print("Difference:", difference)
print("Product:", product)
print("Quotient:", quotient)
print("Floor Division:", floorDivision)
print("Exponent:", exponent)
print("Modulo:", modulo)

#This is an original code of Dionne Jenice A. Ladra

#Ask user to input temperature
temp = float(input("Enter temperature in Celsius (C):"))

#Display 'FREEZING' if below 0
if temp < 0:
    print("FREEZING")

#Display 'COLD' if between 0 and 20
if temp >= 0 and temp <= 20:
    print("COLD")


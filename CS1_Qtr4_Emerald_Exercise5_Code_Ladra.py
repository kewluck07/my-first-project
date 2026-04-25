# This is an original code by Dionne Jenice A. Ladra

# Inputs for Math grade
while True:
    try:
        # Ask for the user's grade then loop if the input is wrong (apply to all subject)
        math_grade = float(input("Enter your Math grade: "))
        if math_grade >0 and math_grade <= 100:
            pass
        else:
            print("Please enter a grade between 0 and 100.")
            continue
        break
    except ValueError:
        print("Please enter a valid number, not letters.")

# Inputs for Science grade
while True:
    try:
        science_grade = float(input("Enter your Science grade: "))
        if science_grade >0 and science_grade <= 100:
            pass
        else:
            print("Please enter a grade between 0 and 100.")
            continue
        break
    except ValueError:
        print("Please enter a valid number, not letters.")

# Inputs for English grade
while True:
    try:
        english_grade = float(input("Enter your English grade: "))
        if english_grade >0 and english_grade <= 100:
            pass
        else:
            print("Please enter a grade between 0 and 100.")
            continue
        break
    except ValueError:
        print("Please enter a valid number, not letters.")

# Inputs for Social Science grade
while True:
    try:
        socsci_grade = float(input("Enter your Social Science grade: "))
        if socsci_grade >0 and socsci_grade <= 100:
            pass
        else:
            print("Please enter a grade between 0 and 100.")
            continue
        break
    except ValueError:
        print("Enter a valid number, not letters.")

# Inputs for Computer Science grade 
while True:
    try:
        compsci_grade = float(input("Enter your Computer Science grade: "))
        if compsci_grade >0 and compsci_grade <= 100:
            pass
        else:
            print("Please enter a grade between 0 and 100.")
            continue
        break
    except ValueError:
        print("Enter a valid number, not letters.")

#Calculate average grade
average_grade = (math_grade + science_grade + english_grade + socsci_grade + compsci_grade) / 5
print(f"Your average grade is: {average_grade:.2f}")

# Equivalent and remarks
if 96 <= average_grade <= 100:
    print("Your equivalent is 1.00 and your remarks is Excellent.")
elif 90 <= average_grade < 96:
    print("Your equivalent is 1.25 and your remarks is Very Good.")
elif 84 <= average_grade < 90:
    print("Your equivalent is 1.50 and your remarks is Very Good.")
elif 78 <= average_grade < 84:
    print("Your equivalent is 1.75 and your remarks is Good.")
elif 72 <= average_grade < 78:
    print("Your equivalent is 2.00 and your remark is Good.")
elif 66 <= average_grade < 72:
    print("Your equivalent is 2.25 and your remarks is Satisfactory.")
elif 60 <= average_grade < 66:
    print("Your equivalent is 2.50 and your remarks is Satisfactory.")
elif 55 <= average_grade < 60:
    print("Your equivalent is 2.75 and your remarks is Fair.")
elif 50 <= average_grade < 55:
    print("Your equivalent is 3.00 and your remarks is Fair.")
elif 40 <= average_grade < 50:
    print("Your equivalent is 4.00 and your remarks is Failed on Condition.")
else:
    print("Your equivalent is 5.00 and your remarks is Failed.")

    
def calculate_result(marks1, marks2, marks3):
    average = (marks1 + marks2 + marks3) / 3
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 50:
        return "C"
    else:
        return "Fail"
try:
    marks1 = float(input("Enter marks 1: "))
    marks2 = float(input("Enter marks 2: "))
    marks3 = float(input("Enter marks 3: "))
    if marks1 < 0 or marks1 > 100 or marks2 < 0 or marks2 > 100 or marks3 < 0 or marks3 > 100:

     print("Invalid marks")
    else:
         print(calculate_result(marks1, marks2, marks3))
except ValueError:
     print("Invalid marks")             
            
def calculate_salary(basic, hra, bonus):
    return basic + hra + bonus
basic = float(input("Enter basic salary: "))
hra = float(input("Enter HRA: "))   
bonus = float(input("Enter bonus: "))
total_salary = calculate_salary(basic, hra, bonus)
print("Total salary:", total_salary)
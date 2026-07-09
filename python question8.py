def calculate_bonus(salary, experience):
    if experience < 2:
        return salary * 0.05
    elif experience < 5:
        return salary * 0.10
    else:
        return salary * 0.15
    return bonus
salary = float(input("Enter salary: "))
experience = int(input("Enter years of experience: "))
print("Bonus amount:", calculate_bonus(salary, experience))
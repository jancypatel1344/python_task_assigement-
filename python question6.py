value = input("Enter value: ")
try:
    number = int(value)
    print(number)
except ValueError:
    print("Invalid input")    
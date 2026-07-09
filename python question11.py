from power_module import calculate_power, NegativeExponentError

try:

    base = int(input("Enter Base: "))
    exponent = int(input("Enter Exponent: "))

    result = calculate_power(base, exponent)

    print(result)

except NegativeExponentError as e:
    print(e)
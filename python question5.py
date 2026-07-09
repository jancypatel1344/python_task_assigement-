month = int(input("Enter month number: "))
match month:
    case 2:
        print("Number of days: 28")
    case 4 | 6 | 9 | 11:
        print("Number of days: 30")
    case 1 | 3 | 5 | 7 | 8 | 10 | 12:
        print("Number of days: 31")
    case _:
        print("Invalid month number")    
try:
    number = int(input("Enter a number : "))
    print("The number entered was", number)

except ValueError as ex:
    print("Exeption", ex)
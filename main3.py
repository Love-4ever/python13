valid = False
while not valid:
    try:
        n = int(input("Enter a number : "))
        while n%2==0:

         print("Bye bye bye")
        valid = True
    except ValueError:
        print("Invalid answer, number not alphabets, did you go to school at all")
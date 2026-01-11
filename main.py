try:
    num1, num2 = eval(input("Enter two numbers, seperated by a comma : "))
    result = num1 / num2
    print("The result is ",result)

except ZeroDivisionError:
    print("Division by zero is an error if you didnt learn math!!!!!🤦‍♀️🤦‍♀️")

except SyntaxError:
    print("Can't you read, use commas, 1,2, not 1 2. Don't you follow instructions!!!!🤣🤣🤣")

except:
    print("You didn't input anything, what are you doing????!!🤬🤬🤬🤬🤬👿👿🗯💢😡😡")

else:
    print("At least you are not dumb🤷‍♀️🤷‍♀️🤷‍♀️🤷‍♀️🤷‍♀️😜")

finally:
    print("This must continue until properly excecuted!☠☠☠☠☠☠☠")
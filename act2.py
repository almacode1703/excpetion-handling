try:
    num1, num2 = eval(input("Enter two numbers, seperated by comma : "))
    result = num1/num2
    print("Result is : ", result)
except ZeroDivisionError:
    print("Division by zero")
except SyntaxError:
    print("Comma is missing... ")
except:
    print("Wrong input...")
else:
    print("No Exception")

finally:
    print("This block will execute no matter what")
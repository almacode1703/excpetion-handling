import traceback
try:
    number = int(input("Enter a number:"))
    print("The number entered is ", number)
except ValueError as e:
    print("Its an exception :", e)
    traceback.print_exc()

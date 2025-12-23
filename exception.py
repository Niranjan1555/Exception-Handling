"""try:
    # some code that may raise an exception

except SomeExceptionType:
    # handle the exception
    """
try:
    a=int(input("Enter a number: "))
    b=int(input("Enter another number: "))
    result=a/b
    print("The result is:", result)
except ZeroDivisionError:
    print("Error: You cannot divide by zero.")

except ValueError:
    print("Error: Invalid input. Please enter numeric values.")

print("Program continues...")

try:
    x = int(input("Enter a number: "))
    y = 10 / x
except ("Zero Division or invalid Error"):
    print("Error occurred")

try:
    num = int(input("Enter a number: "))
except:
    print("Oops")

else:
    print("You entered:", num)


try:
    file = open("example.txt", "r")
    read_data = file.read()
    print(read_data)

except FileNotFoundError:
    print("File not found.")
finally:
    print("Execution completed.")

age = int(input("Enter age: "))
if age < 18:
    raise Exception("Age must be atleast 18! ")
else:
    print("Age is Valid!!")
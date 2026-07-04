print("      🧮The Calculator🧮      ")
print("="*30)
print("1.Addition➕")
print("2.substraction➖")
print("3.multiplication✖️")
print("4.division➗")
operation=input(("what do you want to do?: "))
a=int(input("type a number : "))
b=int(input("type another number : "))
def add(a,b):
    return (a+b)
def substract(a,b):
    return (a-b)
def multiply(a,b):
    return (a*b)
def divide(a,b):
    return (a/b)
try:
    if operation=="addition":
        print(add(a,b))
    elif operation=="substraction":
        print(substract(a,b))
    elif operation=="multiplication":
        print(multiply(a,b))
    else:
        print(divide(a,b))
except ValueError:
    print("Uh oh! That is not a number! Please use the digits 1,2,3,4,5,6,7,8,9 and 0 to make your number!")
except TypeError:
    print("Uh oh! You might have misspelled the operation that you want to do! Please try again!")
except ZeroDivisionError:
    print("Uh oh! We cannot divide a number by 0! Please check what numbers you have entered and try again!")
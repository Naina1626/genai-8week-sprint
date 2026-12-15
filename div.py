def divide():
    try:
        n1=int(input("Enter n1"))
        n2=int(input("Enter n2"))
        res=n1/n2
        print("REs:",res)
    except ZeroDivisionError:
        print("Error: you cannot divide by zero")
    except ValueError:
        print("Error: Please enter valid numbers only")
divide()
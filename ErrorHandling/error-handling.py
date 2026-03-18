while True:
    try:
        age = int(input("Enter your age: "))
        10/age
    except ValueError:
        print("Please enter a valid number.")
    except ZeroDivisionError:
        print("Please enter a number greater than zero.")
    else:
        print(f"You entered: {age}")
        break

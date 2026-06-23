def oddoreven():
    number=input("Give me a number and I'll tell you if its odd or even!!  ")
    try:
        number=float(number)
        if not number.is_integer():
            print(f"{number} is not an integer so its neither odd nor even.")
        else:
            number=int(number)
            if number%2==0:
                print(f"{number} is an even number.")
            else:
                print(f"{number} is an odd number.")

    except ValueError:
        print(f"{number} is not a number.")


oddoreven()
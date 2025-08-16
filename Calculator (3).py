users = {}


def login():
    while True:
        print("Welcome To The Millennium Education Calculator Companion")
        print("Created By The Development Team Of Tulip Tech")
        print("Are You A Registered User? Enter 'Yes' If You Are or 'No' If Not To Make An Account")
        print("Write 'Quit' To Exit The Calculator")
        ab = input("Enter Your Option Here: ")

        if ab == "Yes":
            old_user()
        elif ab == "No":
            new_user()
        elif ab == "Quit":
            print("\nExiting The Calculator...")
            break
        else:
            print("\nInvalid Input Entered. Kindly Enter 'Yes', 'No', or 'Quit'\n")


def new_user():
    print("\nCreate Your New Login Credential")
    create_login = input("Write Your New Username: ")

    if create_login in users:
        print("\nThis Username Is Already Taken! Please Write A Different Username!\n")
    else:
        create_password = input("Write Your New Password: ")
        users[create_login] = create_password
        print("\nNew User Created Successfully!\n")


def old_user():
    print("\nLogin With Your Registered Credential")
    login_name = input("Enter Your Username: ")
    password = input("Enter Your Password: ")

    if login_name in users and users[login_name] == password:
        print("\nSuccessfully Logged In! Welcome!")
        calculator_operations()
    else:
        print("\nInvalid Username Or Password Entered!\n")


def calculator_operations():
    while True:
        print("\nSelect Your Option As Below. Ensure To Enter The Respective Option From Numbers 1 To 8:")
        print("[1] Arithmetic Operations (Addition, Subtraction, Multiplication, Division)")
        print("[2] Check If The Entered Number Is Either Odd Or Even")
        print("[3] Checking The Minimum, Maximum, Average, Or Total From The List Of Numbers")
        print("[4] Calculating The HCF And LCM Of The Entered Numbers")
        print("[5] Checking The Fibonacci Series Of The Entered Number")
        print("[6] Number Conversion From Decimal To Binary, Octal, Hexadecimal, Or Vice Versa")
        print("[7] Calculating Area, Perimeter, Or Volume Of Basic 2D And 3D Shapes")
        print("[8] Logout From The Companion Calculator")

        choice = input("\nEnter Your Option: ")

        if choice == "1":
            repeat_option(arithmetic_operations)
        elif choice == "2":
            repeat_option(check_odd_even)
        elif choice == "3":
            repeat_option(min_max_average_total)
        elif choice == "4":
            repeat_option(calculate_hcf_lcm)
        elif choice == "5":
            repeat_option(fibonacci_series)
        elif choice == "6":
            repeat_option(number_conversion)
        elif choice == "7":
            calculate_shapes()
        elif choice == "8":
            print("\nLogged Out From The Calculator Companion...\n")
            break
        else:
            print("\nInvalid Choice Entered. Please Enter One Of The Numbers From 1 to 8\n")


def repeat_option(func):
    while True:
        func()
        print("Would You Like To Reuse This Option?")
        choice = input("Yes/No: ")
        if choice == "No":
            break


def arithmetic_operations():
    num1 = float(input("\nEnter Your First Numerical Value: "))
    num2 = float(input("Enter Your Second Numerical Value: "))
    operation = input("Select Your Arithmetic Operation ('+', '-', '*', '/'): ")

    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
        result = num1 / num2 if num2 != 0 else "You Cannot Divide By Zero"
    else:
        result = "\nInvalid Arithmetic Operation Selected!"

    print("\nResult As Per The Input:", num1, operation, num2, "=", result, "\n")


def check_odd_even():
    num_to_check = float(input("\nEnter A Numerical Value To Check If It Is An Odd Or Even Number: "))
    result = "Even" if num_to_check % 2 == 0 else "Odd"
    print(f"\nThe Numerical Value {num_to_check} Is An {result} Number\n")


def min_max_average_total():
    num_list = []
    count = int(input("\nEnter The Amount Of Numerical Values You Wish To Add In The List: "))
    for i in range(count):
        num = float(input(f"Enter The Numerical Value {i + 1}: "))
        num_list.append(num)

    average = sum(num_list) / count
    minimum = min(num_list)
    maximum = max(num_list)
    total = sum(num_list)

    print(f"\nAs Per Your Numerical Value List:")
    print(f"The Average Is: {average}")
    print(f"The Minimum Value Is: {minimum}")
    print(f"The Maximum Value Is: {maximum}")
    print(f"The Total Sum Is: {total}\n")


def calculate_hcf_lcm():
    def calculate_hcf(x, y):
        while y:
            x, y = y, x % y
        return x

    def calculate_lcm(x, y):
        lcm = (x * y) // calculate_hcf(x, y)
        return lcm

    num1 = float(input("\nEnter The First Numerical Value: "))
    num2 = float(input("Enter The Second Numerical Value: "))

    hcf_result = calculate_hcf(num1, num2)
    lcm_result = calculate_lcm(num1, num2)

    print("\nAs Per Your Input")
    print(f"The HCF Of The Numerical Values {num1} And {num2} Is: {hcf_result}")
    print(f"The LCM Of The Numerical Values {num1} And {num2} Is: {lcm_result}\n")


def fibonacci_series():
    def generate_fibonacci(n):
        fib_series = []
        a, b = 0, 1

        while a < n:
            fib_series.append(a)
            a, b = b, a + b

        return fib_series

    try:
        number = int(input("\nEnter A Numerical Value That Matches Closest To The Fibonacci Sequence: "))
        if number < 0:
            print("\nPlease Enter A Positive Numerical Value Only.\n")
        else:
            series = generate_fibonacci(number)
            print(f"\nFibonacci Series Up To {number} Is:")
            print(series, "\n")
    except ValueError:
        print("\nPlease Enter A Positive Numerical Value Only.\n")


def number_conversion():
    def decimal_to_binary(decimal_num):
        return bin(decimal_num)[2:]

    def decimal_to_octal(decimal_num):
        return oct(decimal_num)[2:]

    def decimal_to_hexadecimal(decimal_num):
        return hex(decimal_num)[2:]

    def binary_octal_hex_to_decimal(num, base):
        return int(num, base)

    print("\nNumber Conversion Mode (From Decimal To Binary, Octal, Hexadecimal, And Vice Versa)")
    print("Please Select The Option You Wish To Proceed With")
    print("[1] Decimal To Binary")
    print("[2] Decimal To Octal")
    print("[3] Decimal To Hexadecimal")
    print("[4] Binary/Octal/Hexadecimal To Decimal")
    choice = int(input("\nEnter Your Option: "))

    if choice == 1:
        decimal_num = int(input("\nEnter A Decimal Number: "))
        binary_num = decimal_to_binary(decimal_num)
        print(f"\nBinary Equivalent Of {decimal_num} Is: {binary_num}\n")
    elif choice == 2:
        decimal_num = int(input("\nEnter A Decimal Number: "))
        octal_num = decimal_to_octal(decimal_num)
        print(f"\nOctal Equivalent Of {decimal_num} Is: {octal_num}\n")
    elif choice == 3:
        decimal_num = int(input("\nEnter A Decimal Number: "))
        hexadecimal_num = decimal_to_hexadecimal(decimal_num)
        print(f"\nHexadecimal Equivalent Of {decimal_num} Is: {hexadecimal_num.upper()}\n")
    elif choice == 4:
        num = input("\nEnter The Numerical Value (Binary/Octal/Hexadecimal): ")
        base = int(input("Enter The Base Of The Numerical Value ('2' If Binary, '8' If Octal, '16' If hexadecimal): "))
        decimal_result = binary_octal_hex_to_decimal(num, base)
        print(f"\nDecimal Equivalent Of ({num}){base} Is: {decimal_result}\n")
    else:
        print("\nInvalid Option Entered, Select The Right Option")
        number_conversion()


def calculate_shapes():
    print("\nShape Area, Perimeter, And Volume Mode")
    print("Select The Options Below For Getting The Area And Perimeter For the 2D Shape Options Below")
    print("[1] A Triangle")
    print("[2] A Circle")
    print("[3] A Square")
    print("[4] A Rectangle")
    print("Or Select The Options Below For The Volume Of The 3D Shapes")
    print("[5] A Cube")
    print("[6] A Cuboid")
    print("[7] A Sphere")
    print("[8] A Triangular Prism")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        repeat_option(calculate_triangle)
    elif choice == 2:
        repeat_option(calculate_circle)
    elif choice == 3:
        repeat_option(calculate_square)
    elif choice == 4:
        repeat_option(calculate_rectangle)
    elif choice == 5:
        repeat_option(calculate_cube)
    elif choice == 6:
        repeat_option(calculate_cuboid)
    elif choice == 7:
        repeat_option(calculate_sphere)
    elif choice == 8:
        repeat_option(calculate_triangular_prism)
    else:
        print("\nInvalid Option Entered, Select The Right Option!")
        calculate_shapes()


def calculate_triangle():
    base = float(input("\nEnter The Base Length Of The Triangle: "))
    height = float(input("Enter The Height Of The Triangle: "))
    perimeter = base * 2 + height
    area = 0.5 * base * height
    print(f"\nThe Perimeter Of The Triangle As Per Your Input Is: {perimeter}")
    print(f"The Area Of The Triangle As Per Your Input Is: {area}\n")


def calculate_circle():
    radius = float(input("\nEnter The Radius Of The Circle: "))
    circumference = 2 * 3.14 * radius
    area = 3.14 * (radius ** 2)
    print(f"\nThe Circumference Of The Circle As Per Your Input Is: {circumference}")
    print(f"The Area Of The Circle As Per Your Input Is: {area}\n")


def calculate_square():
    side = float(input("\nEnter the Side Length Of The Square: "))
    perimeter = 4 * side
    area = side ** 2
    print(f"\nThe Perimeter Of The Square As Per Your Input Is: {perimeter}")
    print(f"The Area Of The Square As Per Your Input Is: {area}\n")


def calculate_rectangle():
    length = float(input("\nEnter The Length Of Your Rectangle: "))
    breadth = float(input("Enter The Breadth Of Your Rectangle: "))
    perimeter = 2 * (length + breadth)
    area = length * breadth
    print(f"\nThe Perimeter Of The Rectangle As Per Your Input Is: {perimeter}")
    print(f"The Area Of The Rectangle As Per Your Input Is: {area}\n")


def calculate_cube():
    side = float(input("\nEnter The Side Length Of The Cube: "))
    volume = side ** 3
    print(f"\nThe Volume Of The Cube As Per Your Input Is: {volume}\n")


def calculate_cuboid():
    length = float(input("\nEnter The Length Of The Cuboid: "))
    breadth = float(input("Enter The Breadth Of The Cuboid: "))
    height = float(input("Enter The Height Of The Cuboid: "))
    volume = length * breadth * height
    print(f"\nThe Volume Of The Cuboid As Per Your Input Is: {volume}\n")


def calculate_sphere():
    radius = float(input("\nEnter The Radius Of The Sphere: "))
    volume = (4 * 3.14 * radius ** 3) / 3
    print(f"\nThe Volume Of The Sphere As Per Your Input Is: {volume}\n")


def calculate_triangular_prism():
    base = float(input("\nEnter The Base Of The Triangular Prism: "))
    height = float(input("Enter The Height Of The Triangular Prism: "))
    length = float(input("Enter The Length Of The Triangular Prism: "))
    volume = 0.5 * base * height * length
    print(f"\nThe Volume Of The Triangular prism As Per your Input Is: {volume}\n")


login()

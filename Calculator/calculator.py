def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def wrong_sign():
    print("Please choose a valid operation.")
    return input("Pick an operation (+  -  *  /): ")


putting_number = True


while putting_number:
    n1 = int(input("What is your 1st number: "))
    sign = input("Pick an operation (+  -  *  /): ")
    while sign not in operations:
        sign = wrong_sign()

    n2 = int(input("What is your 2nd number: "))

    result = operations[sign](n1, n2)
    print(f"{n1} {sign} {n2} = {result}")

    should_continue = input("Are there any other numbers? Type 'yes' or 'no'.\n").lower()
    if should_continue == "no":
        putting_number = False

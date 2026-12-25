from MANU import MENU, coins_value, resources

a = MENU["espresso"]
b = MENU["latte"]
c = MENU["cappuccino"]

quarters = coins_value["quarters"]
dimes = coins_value["dimes"]
nickels = coins_value["nickels"]
pennies = coins_value["pennies"]


# Collect payment
def you_pay():
    def total_pay(quarters, dimes, nickels, pennies):
        return (
            number_of_quarters * quarters
            + number_of_dimes * dimes
            + number_of_nickels * nickels
            + number_of_pennies * pennies
        )

    number_of_quarters = int(input("Number of quarters: "))
    number_of_dimes = int(input("Number of dimes: "))
    number_of_nickels = int(input("Number of nickels: "))
    number_of_pennies = int(input("Number of pennies: "))

    total = total_pay(quarters, dimes, nickels, pennies)

    print(f"Total payment: ${total:.2f}")
    return round(total, 2)


# Process payment
def bill_pay(cost):
    payment = you_pay()
    continue_payment = True

    while continue_payment:
        if payment == cost:
            continue_payment = False
            print("Thanks!")

        elif payment < cost:
            short = cost - payment
            print(f"You need to pay ${short:.2f} more.")
            payment += you_pay()
            payment = round(payment, 2)

        elif payment > cost:
            over_pay = payment - cost
            continue_payment = False
            print(f"You get back ${over_pay:.2f}")
            print("Thanks!")


# Check espresso availability
def available_espresso():
    water_needed = MENU["espresso"]["ingredients"]["water"]
    coffee_needed = MENU["espresso"]["ingredients"]["coffee"]

    if resources["water"] < water_needed:
        return False

    elif resources["coffee"] < coffee_needed:
        return False

    else:
        return True


# Check latte availability
def available_latte():
    water_needed = MENU["latte"]["ingredients"]["water"]
    milk_needed = MENU["latte"]["ingredients"]["milk"]
    coffee_needed = MENU["latte"]["ingredients"]["coffee"]

    if resources["water"] < water_needed:
        return False

    elif resources["milk"] < milk_needed:
        return False

    elif resources["coffee"] < coffee_needed:
        return False

    else:
        return True


# Check cappuccino availability
def available_cappuccino():
    water_needed = MENU["cappuccino"]["ingredients"]["water"]
    milk_needed = MENU["cappuccino"]["ingredients"]["milk"]
    coffee_needed = MENU["cappuccino"]["ingredients"]["coffee"]

    if resources["water"] < water_needed:
        return False

    elif resources["milk"] < milk_needed:
        return False

    elif resources["coffee"] < coffee_needed:
        return False

    else:
        return True


# Deduct espresso resources
def deduct_espresso():
    water_needed = MENU["espresso"]["ingredients"]["water"]
    coffee_needed = MENU["espresso"]["ingredients"]["coffee"]

    resources["water"] = resources["water"] - water_needed
    resources["coffee"] = resources["coffee"] - coffee_needed


# Deduct latte resources
def deduct_latte():
    water_needed = MENU["latte"]["ingredients"]["water"]
    milk_needed = MENU["latte"]["ingredients"]["milk"]
    coffee_needed = MENU["latte"]["ingredients"]["coffee"]

    resources["water"] = resources["water"] - water_needed
    resources["milk"] = resources["milk"] - milk_needed
    resources["coffee"] = resources["coffee"] - coffee_needed


# Deduct cappuccino resources
def deduct_cappuccino():
    water_needed = MENU["cappuccino"]["ingredients"]["water"]
    milk_needed = MENU["cappuccino"]["ingredients"]["milk"]
    coffee_needed = MENU["cappuccino"]["ingredients"]["coffee"]

    resources["water"] = resources["water"] - water_needed
    resources["milk"] = resources["milk"] - milk_needed
    resources["coffee"] = resources["coffee"] - coffee_needed


# Report
def report_resources(money):
    print(f"Water: {resources['water']}ml")
    print(f"Milk: {resources['milk']}ml")
    print(f"Coffee: {resources['coffee']}g")
    print(f"Money: ${money:.2f}")


# Main_Code

money = 0
coffee_available = True

while coffee_available:
    choice = input(
        "What would you like? a.espresso/b.latte/c.cappuccino/off/report: "
    ).strip().lower()

    if choice == "a":
        if available_espresso():
            print(f"Please pay ${a['cost']:.2f}")
            bill_pay(a["cost"])
            deduct_espresso()
            money += a["cost"]
            print("Enjoy your espresso!")

        else:
            print("Sorry! Not enough ingredients.")

    elif choice == "b":
        if available_latte():
            print(f"Please pay ${b['cost']:.2f}")
            bill_pay(b["cost"])
            deduct_latte()
            money += b["cost"]
            print("Enjoy your latte!")

        else:
            print("Sorry! Not enough ingredients.")

    elif choice == "c":
        if available_cappuccino():
            print(f"Please pay ${c['cost']:.2f}")
            bill_pay(c["cost"])
            deduct_cappuccino()
            money += c["cost"]
            print("Enjoy your cappuccino!")

        else:
            print("Sorry! Not enough ingredients.")

    elif choice == "report":
        report_resources(money)

    elif choice == "off":
        coffee_available = False
        print("Coffee machine turned off.")

    else:
        print("Invalid selection.")
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
from menu import Menu


# Money = 0
# menu = Menu()
# coffee_maker = CoffeeMaker()
# money_machine = MoneyMachine()

coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()
menu = Menu()

Money = 0
turn_on = True

while turn_on:
    choice = input(f"What would you like? (espresso/latte/cappuccino/): ").lower()
    if choice == "off":
        turn_on = False
    elif choice == "report":
        coffee_maker.report()
        money_machine.report()
    else:
        drink = menu.find_drink(choice)
        if drink:
            if coffee_maker.is_resource_sufficient(drink):
                if money_machine.make_payment(drink.cost):
                        coffee_maker.make_coffee(drink)

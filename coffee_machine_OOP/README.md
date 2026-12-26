# Coffee Machine: OOP Version

This coffee machine is built with Object-Oriented Programming (OOP). Each part of the machine is its own class. The version in the `coffee_machine` folder does the same job with functions and dictionaries.

One difference: if you do not pay enough here, the machine refunds your money. The other version asks you to pay the rest.

I made it to practice working with classes and objects across several files. It is based on the coffee machine project from the 100 Days of Python course.

## Files

| File | What it does |
|---|---|
| `main.py` | Runs the machine and connects the classes |
| `menu.py` | `MenuItem` and `Menu`: the drinks, their ingredients and prices |
| `coffee_maker.py` | `CoffeeMaker`: checks and uses water, milk and coffee |
| `money_machine.py` | `MoneyMachine`: takes coins, gives change and tracks money earned |

## Menu

| Drink | Water | Milk | Coffee | Price |
|---|---|---|---|---|
| Espresso | 50ml | 0ml | 18g | $1.50 |
| Latte | 200ml | 150ml | 24g | $2.50 |
| Cappuccino | 250ml | 50ml | 24g | $3.00 |

## How to Run

1. Install Python 3.
2. Keep all 4 Python files in the same folder.
3. Run `python main.py`

Type `espresso`, `latte` or `cappuccino` to order, `report` to see what is left, or `off` to stop.

## What I Practiced

- Creating objects from classes
- Using attributes and methods
- Passing one object to another
- Splitting a program into several files

## Known Limits

- Leaving a coin amount blank, or typing letters, stops the program with an error.
- There is no way to refill the machine..

-------Organized by Claude😀------

# ☕ Coffee Machine – Python Project

## Project Overview

This is a simple coffee machine simulator developed using Python. The program allows users to select coffee, insert coins, receive change, and check the machine's remaining resources.

This project was developed to practice Python programming fundamentals and problem-solving skills.

## Features

- Select espresso, latte, or cappuccino.
- Check ingredient availability.
- Accept payment using coins.
- Request additional payment if necessary.
- Return change for overpayment.
- Automatically deduct ingredients after each purchase.
- Track total money collected.
- Display a resource report.
- Turn off the coffee machine.

## Coffee Menu

| Selection | Coffee | Price |
|---|---|---:|
| a | Espresso | $1.50 |
| b | Latte | $2.50 |
| c | Cappuccino | $3.00 |

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Keep `MANU.py` and the main Python file in the same folder.
4. Open the main Python file in PyCharm or another Python IDE.
5. Run the program.

No external Python libraries are required.

## How to Operate

Enter one of the following commands when prompted:

| Command | Action |
|---|---|
| `a` | Order espresso |
| `b` | Order latte |
| `c` | Order cappuccino |
| `report` | Display resources and total revenue |
| `off` | Turn off the machine |

After selecting a coffee, enter the number of quarters, dimes, nickels, and pennies to complete your payment.

## Example

```text
What would you like? a.espresso/b.latte/c.cappuccino/off/report: a

Please pay $1.50
Number of quarters: 6
Number of dimes: 0
Number of nickels: 0
Number of pennies: 0

Total payment: $1.50
Thanks!
Enjoy your espresso!
```

Enter `report` to check the remaining resources:

```text
Water: 250ml
Milk: 200ml
Coffee: 82g
Money: $1.50
```

## Python Concepts Practiced

- Variables and data types
- Dictionaries and nested dictionaries
- Functions
- Parameters and return values
- Conditional statements
- While loops
- Boolean values
- Arithmetic operators
- User input
- String formatting
- Module imports

## Future Improvements

- Validate coin inputs.
- Add a payment cancellation option.
- Add a resource refill option.
- Reduce repetitive code.

## About This Project

This project is part of my Python learning journey, focusing on building practical applications and strengthening my programming fundamentals.

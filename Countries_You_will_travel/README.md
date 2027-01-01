# Countries You Will Travel

A fun Python game. Type your name, and the program tells you which countries you will visit.

I made up this idea myself to practice Python and pandas.

## How to play

1. Install pandas:

   ```
   pip install pandas
   ```

2. Open this folder in the terminal and run the game:

   ```
   python Countries_You_will_travel.py
   ```

3. Type your name and press Enter. The game shows your countries.

## How it works

- The program takes the first two letters of your first name and turns them into capital letters.
- It reads `data .csv`, a list of 249 countries and territories with their two-letter codes.
- For each of your two letters, it finds every country **code** that starts with that letter.
- It prints the list. Those are the countries you will visit.

**Example:** Kabir gives K and A.

| Letter | Some of the countries |
|---|---|
| K | Cambodia (KH), Kenya (KE), Kuwait (KW) |
| A | Argentina (AR), Australia (AU), United Arab Emirates (AE) |

The game matches the code, not the country name. That is why Cambodia shows up for K: its code is KH.

## Files

| File | What it is |
|---|---|
| [Countries_You_will_travel.py](Countries_You_will_travel.py) | The game |
| [data .csv](data%20.csv) | Country names and codes |

## What I practiced

- Reading a CSV file with `pandas`
- Going through a table row by row with `iterrows()`
- A `for` loop inside another `for` loop
- String tools: `.upper()`, `.split()`, `.startswith()` and slicing
- Adding results to a list with `.append()`

## Next steps

- Pick only a few random countries, so the trip feels like a real prediction
- Fix the count, which is one too high because the list starts with `"\n"`
- Show a message when the name is left empty, so the game does not crash.

Thanks!

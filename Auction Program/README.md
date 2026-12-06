# Secret Auction

A small Python program that runs a secret auction from the command line. Each person types their name and bid, the screen clears so the next person cannot see it, and the program announces the highest bidder at the end.

I am learning Python through a 100 Days of Python challenge, and this is one of my practice projects. The code is simple on purpose. I am using it to understand how the basics fit together.

## How to run it

You need Python 3. No extra packages.

```bash
python secret_auction.py
```

## Example

```
Name of the bidder: Alex
What is your bid: 120
Any other bidders? Type 'yes' or 'no': yes

(screen clears)

Name of the bidder: Sam
What is your bid: 150
Any other bidders? Type 'yes' or 'no': no
The winner is Sam with a bid of $150
```

## What I practiced

- Storing data in a dictionary (name as the key, bid as the value)
- Running a `while` loop until the user says stop
- Writing a function that returns two values (`return name, bid`)
- Looping through a dictionary to find the highest value
- Using `.lower()` so "Yes" and "YES" still work

## Known limits

- If someone types a word instead of a number for the bid, the program crashes.
- If two people bid the same top amount, the first one entered wins.
- If the same name is entered twice, the second bid replaces the first.
- The screen "clear" just prints 100 blank lines, so you can still scroll up and see old bids.

## Want to help?

Please test it, try to break it, and improve it. Some ideas:

- Handle bad input without crashing (`try` / `except`)
- Announce a tie when two people have the same top bid
- Stop someone from entering a bid of zero or a negative number
- Find the winner in one line with `max(bids, key=bids.get)`

Open an issue or a pull request with your change. I would like to learn from how you solve it.

## Author

Mohammad Anowarul Kabir — [GitHub](https://github.com/makbd71)

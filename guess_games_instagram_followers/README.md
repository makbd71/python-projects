# Higher or Lower: Instagram Followers

A guessing game in the terminal. The game shows two famous people or brands, and you guess which one has more Instagram followers. Each right answer adds a point. One wrong answer ends the game.

This is my Day 14 project from the 100 Days of Python course. The data and the ASCII art come from the course.

## How to play

1. Put `insta_followers.py`, `art.py` and `game_data.py` in the same folder, then run:

   ```
   python insta_followers.py
   ```

2. Read A and B: the name, what they do, and their country.
3. Type `a` or `b` and press Enter.
4. If you are right, your score goes up, B moves up to become the new A, and a new B appears.
5. If you are wrong, the game ends and shows your final score.
6. If you type anything other than `a` or `b`, the game asks again.

You need Python 3.12 or newer, because some f-strings use double quotes inside double quotes.

## Example

```
A: Cristiano Ronaldo,  Footballer, Portugal
VS
B: Instagram,  Social media platform, United States
which one is higher 'a' or 'b': x
wrong input, please input a or b
which one is higher 'a' or 'b': b
your score: 1
You are right.
A: Instagram,  Social media platform, United States
VS
B: Ariana Grande,  Musician and actress, United States
which one is higher 'a' or 'b': b
you loss.
your final score 1
```

## How it works

- `game_data.py` holds a list of dictionaries. Each one has a `name`, `follower_count`, `description` and `country`.
- `random.randint()` picks A and B. A `while` loop picks again if B is the same as A.
- The follower count is never shown, because that is the answer.
- `guess()` returns what you typed in lower case. `wrong_input()` asks again until you type `a` or `b`.
- `score_counter()` adds 1 to the score, prints it and returns the new score.
- A `game_continue` flag keeps the main `while` loop running until you get one wrong.

## What I learned

- Lists of dictionaries, and reading values by key, like `a["follower_count"]`
- The difference between `data[2]` (picks an item) and `[2]` (makes a new list)
- Functions that return a value, and saving it: `score = score_counter(score)`
- `score += 1` adds one. `score =+ 1` just sets the score to 1.
- A `while` loop that keeps asking until the input is valid
- Code outside a loop runs once. Code inside it runs every round.

## Next steps

- Handle a tie. Right now, if both have the same follower count, every answer loses.
- Use `random.choice(data)` instead of picking a random index
- Clear the screen between rounds, so only the current round shows

## Author

Mohammad Anowarul Kabir — [GitHub](https://github.com/makbd71)

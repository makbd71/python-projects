import random

number_guessed = random.randint(1, 100)

print(f"""I am thinking of a number between 1 - 100. 
And please select your difficulty easy means you got 5 attempt chance and Hard means 3 attempt""")


level = input("Choose a difficulty. Type 'Easy' or 'Hard': ").lower()


# def wrong_choice():
#     print(f"""You made invalid choice, you should choice 'easy' or 'hard' """)
#     input("Choose a difficulty. Type 'Easy' or 'Hard': ").lower()
#     return result(())


attempt = 0

if level == "easy":
    max_attempts = 5
elif level == "hard":
    max_attempts = 3
# else:
#     wrong_choice()

continue_game = True


def result(make_a_guess):
    global continue_game

    if make_a_guess > number_guessed:
        print("Too high")
    elif make_a_guess < number_guessed:
        print("Too low")
    elif make_a_guess == number_guessed:
        continue_game = False
        print("You did it!!! Awesome")


while continue_game and attempt < max_attempts:

    make_a_guess = int(input("Make a guess: "))
    attempt += 1
    result(make_a_guess)
    print(f"Attempts used: {attempt}")

if attempt == max_attempts and continue_game:
    print(f"Game over! Thif attempt == max_attempts and continue_game:
    print(f"Game over! The number was {number_guessed}.

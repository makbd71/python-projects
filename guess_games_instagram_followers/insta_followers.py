from art import logo, vs

from game_data import data

import random

# print(len(data))
# print(data[0].keys())

print(logo)

a = data[random.randint(0, len(data) - 1)]
print(f"A: {a["name"]},  {a["description"]}, {a["country"]}")
# print(f"A: {a["name"]},  {a["description"]}, {a["follower_count"]} ,  {a["country"]}")


b = data[random.randint(0, len(data) - 1)]
while b==a:
    b = data[random.randint(0, len(data) - 1)]
# print(f"B: {b["name"]},  {b["description"]}, {b["follower_count"]},  {b["country"]}")
print(vs)
print(f"B: {b["name"]},  {b["description"]}, {b["country"]}")

score = 0

def score_counter(score):
    score = score + 1
    print(f"your score: {score}")
    return score

def guess():
    return input(f"which one is higher 'a' or 'b': ").lower()

def wrong_input():
    print(f"wrong input, please input a or b")
    return guess()

game_continue = True

while game_continue:
    user_guess = guess()
    while user_guess != "a" and user_guess != "b":
        user_guess = wrong_input()
    if user_guess == "a":
        if a["follower_count"] > b["follower_count"]:
            score = score_counter(score)
            print(f"You are right.")
        else:
            game_continue = False
            print(f"you loss.")
    elif user_guess == "b":
        if b["follower_count"] > a["follower_count"]:
            score = score_counter(score)
            print(f"You are right.")
        else:
            game_continue = False
            print(f"you loss.")

    if game_continue:
        a = b
        b = data[random.randint(0, len(data) - 1)]
        while b == a:
            b = data[random.randint(0, len(data) - 1)]
        print(f"A: {a['name']},  {a['description']}, {a['country']}")
        print(vs)
        print(f"B: {b['name']},  {b['description']}, {b['country']}")
print(f"your final score {score}")

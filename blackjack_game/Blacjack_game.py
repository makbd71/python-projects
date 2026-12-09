import random
from art import logo

print(logo)

values = { "A" : 11,
           "K" : 10,
           "Q" : 10,
           "J" : 10,
        }

cards = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "K", "Q", "J"]

your_cards_final = []
computer_cards_final = []


def card_modification(new_cards, cards_final):
    for card in new_cards:
        if card in values:
            cards_final.append(values[card])
        else:
            cards_final.append(int(card))

    # Ace counts as 1 if 11 takes you over 21
    while sum(cards_final) > 21 and 11 in cards_final:
        cards_final.remove(11)
        cards_final.append(1)


your_cards = random.choices(cards, k=2)
computer_cards = random.choices(cards, k=2)

card_modification(your_cards, your_cards_final)
card_modification(computer_cards, computer_cards_final)

print("Your cards:", your_cards_final, "Total:", sum(your_cards_final))
print("Computer's first card:", computer_cards_final[0])

wanna_take_card = True

while wanna_take_card:
    continue_for_nxt_card = input("want to take another card? Type 'Y' or 'N' to pass : ")

    if continue_for_nxt_card.lower() == "n":
        wanna_take_card = False
    else:
        your_cards = random.choices(cards, k=1)
        card_modification(your_cards, your_cards_final)
        print("Your cards:", your_cards_final, "Total:", sum(your_cards_final))

        if sum(your_cards_final) >= 21:
            wanna_take_card = False

#####_________________________________________________####

your_cards_final_total = sum(your_cards_final)
computer_cards_final_total = sum(computer_cards_final)

# Computer takes cards until it has at least 17
if your_cards_final_total <= 21:
    while computer_cards_final_total < 17:
        computer_cards = random.choices(cards, k=1)
        card_modification(computer_cards, computer_cards_final)
        computer_cards_final_total = sum(computer_cards_final)

print("Your final cards:", your_cards_final, "Total:", your_cards_final_total)
print("Computer final cards:", computer_cards_final, "Total:", computer_cards_final_total)

if your_cards_final_total > 21:
    print("You went over 21. You lose :(")
elif computer_cards_final_total > 21:
    print("Computer went over 21. you WON!!!")
elif your_cards_final_total > computer_cards_final_total:
    print("you WON!!!")
elif your_cards_final_total < computer_cards_final_total:
    print("You lose :(")
else:
    print("Tie :(")
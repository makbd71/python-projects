def get_bid():
    name = input("Name of the bidder: ")
    bid = int(input("What is your bid: "))
    return name, bid


bids = {}
ask_for_bidding = "yes"

while ask_for_bidding == "yes":
    name, bid = get_bid()
    bids[name] = bid
    ask_for_bidding = input("Any other bidders? Type 'yes' or 'no': ").lower()
    if ask_for_bidding == "yes":
        print("\n" * 100)

winner = ""
winner_bid = 0

for name in bids:
    if bids[name] > winner_bid:
        winner_bid = bids[name]
        winner = name

print(f"The winner is {winner} with a bid of ${winner_bid}")  

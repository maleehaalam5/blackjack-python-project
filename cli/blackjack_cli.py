import random

def create_deck():
    ranks=['2','3','4','5','6','7','8','9','10','J','Q','K','A']
    suits=['♠','♥','♦','♣']
    deck=[(r,s) for s in suits for r in ranks]
    random.shuffle(deck)
    return deck

def get_value(hand):
    value=0; aces=0
    for r,s in hand:
        if r.isdigit(): value+=int(r)
        elif r in ['J','Q','K']: value+=10
        else: value+=11; aces+=1
    while value>21 and aces: value-=10; aces-=1
    return value

def play():
    deck=create_deck()
    p=[deck.pop(),deck.pop()]
    d=[deck.pop(),deck.pop()]
    print("Your hand:",p,get_value(p))
    print("Dealer shows:",d[1])
    while True:
        c=input("Hit or Stand? ")
        if c=='h':
            p.append(deck.pop())
            print("You drew:",p[-1],get_value(p))
            if get_value(p)>21: print("Bust!"); return
        else: break
    print("Dealer:",d,get_value(d))
    while get_value(d)<17:
        d.append(deck.pop())
        print("Dealer drew:",d[-1],get_value(d))
    print("Final:",get_value(p),get_value(d))

if __name__=='__main__': play()

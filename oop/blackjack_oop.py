import random

class Card:
    def __init__(self,r,s): self.rank=r; self.suit=s
    def __str__(self): return f"{self.rank}{self.suit}"

class Deck:
    def __init__(self):
        ranks=['2','3','4','5','6','7','8','9','10','J','Q','K','A']
        suits=['♠','♥','♦','♣']
        import random
        self.cards=[Card(r,s) for s in suits for r in ranks]
        random.shuffle(self.cards)
    def deal(self): return self.cards.pop()

class Hand:
    def __init__(self):
        self.cards=[]; self.value=0; self.aces=0
    def add(self,c):
        self.cards.append(c)
        if c.rank.isdigit(): self.value+=int(c.rank)
        elif c.rank in ['J','Q','K']: self.value+=10
        else: self.value+=11; self.aces+=1
        while self.value>21 and self.aces:
            self.value-=10; self.aces-=1
    def __str__(self): return " ".join(str(c) for c in self.cards)

class BlackjackGame:
    def __init__(self):
        self.deck=Deck(); self.p=Hand(); self.d=Hand()
    def play(self):
        for _ in range(2):
            self.p.add(self.deck.deal())
            self.d.add(self.deck.deal())
        print("Your hand:",self.p,self.p.value)
        print("Dealer shows:",self.d.cards[1])
        while True:
            c=input("Hit or Stand? ")
            if c=='h':
                card=self.deck.deal()
                self.p.add(card)
                print("You drew:",card,self.p.value)
                if self.p.value>21: print("Bust!"); return
            else: break
        print("Dealer:",self.d,self.d.value)
        while self.d.value<17:
            c=self.deck.deal(); self.d.add(c)
            print("Dealer drew:",c,self.d.value)
        print("Final:",self.p.value,self.d.value)

if __name__=="__main__": BlackjackGame().play()

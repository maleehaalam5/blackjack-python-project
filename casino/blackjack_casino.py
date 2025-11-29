import random
def deck():
    r=['2','3','4','5','6','7','8','9','10','J','Q','K','A']
    s=['♠','♥','♦','♣']
    d=[(x,y)for y in s for x in r]
    random.shuffle(d);return d

def val(h):
    v=0;a=0
    for r,s in h:
        if r.isdigit():v+=int(r)
        elif r in ['J','Q','K']:v+=10
        else:v+=11;a+=1
    while v>21 and a:v-=10;a-=1
    return v

def game():
    chips=100
    while chips>0:
        print("Chips:",chips)
        b=int(input("Bet: "))
        if b>chips: continue
        d=deck()
        p=[d.pop(),d.pop()]
        e=[d.pop(),d.pop()]
        print("You:",p,val(p),"Dealer:",e[1])
        while True:
            c=input("Hit/Stand? ")
            if c=='h':
                p.append(d.pop()); print("Drew",p[-1],val(p))
                if val(p)>21: chips-=b; break
            else: break
        if val(p)<=21:
            print("Dealer:",e,val(e))
            while val(e)<17:
                e.append(d.pop()); print("Dealer drew",e[-1])
            if val(e)>21 or val(p)>val(e): chips+=b
            elif val(p)<val(e): chips-=b
        if chips<=0: print("Out of chips!")

if __name__=='__main__': game()

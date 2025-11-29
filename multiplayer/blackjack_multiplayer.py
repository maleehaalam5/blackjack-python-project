import random
# simplified multiplayer version
def deck(): 
    r=['2','3','4','5','6','7','8','9','10','J','Q','K','A']
    s=['♠','♥','♦','♣']
    d=[(x,y) for y in s for x in r]
    random.shuffle(d); return d

def val(h):
    v=0;a=0
    for r,s in h:
        if r.isdigit():v+=int(r)
        elif r in ['J','Q','K']:v+=10
        else:v+=11;a+=1
    while v>21 and a:v-=10;a-=1
    return v

def game():
    d=deck()
    p1=[d.pop(),d.pop()]
    p2=[d.pop(),d.pop()]
    de=[d.pop(),d.pop()]
    for name,p in {"P1":p1,"P2":p2}.items():
        print(name,p,val(p))
        while True:
            c=input(f"{name} Hit or Stand? ")
            if c=='h':
                p.append(d.pop())
                print("Drew",p[-1],val(p))
                if val(p)>21: break
            else: break
    print("Dealer:",de,val(de))
    while val(de)<17:
        de.append(d.pop())
        print("Dealer drew:",de[-1],val(de))
    print("P1 vs Dealer:",val(p1),val(de))
    print("P2 vs Dealer:",val(p2),val(de))

if __name__=='__main__': game()

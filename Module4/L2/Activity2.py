def palinr(tupl):
    e=len(tupl)-1
    s=0
    while(s<e):
        if tupl[s]!=tupl[e]:
            return False
        s+=1
        e-=1
        return True
tup=(1,2,3,3,2,1)
if(palinr(tup)):
    print("its palinrome")
else:
    print("not a palinrome")
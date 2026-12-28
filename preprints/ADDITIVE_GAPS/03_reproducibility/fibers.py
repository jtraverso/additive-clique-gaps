"""Rebuild the graphs in Theorem 1.3 and check integral and fractional certificates."""
from itertools import combinations
from fractions import Fraction
from collections import Counter
import json

def check(t,b):
    q=5*b
    def adj(i,j):
        a,x=divmod(i,q)
        c,y=divmod(j,q)
        return a!=c or (a==0 and x//5==y//5 and (x-y)%5 in (1,4))
    def expand(K,tail):
        if len(K)>=t:
            yield K
        for k,v in enumerate(tail):
            yield from expand(K+(v,),[w for w in tail[k+1:] if adj(w,v)])
    n=t*q
    cliques=list(expand((),list(range(n))))
    targets={T for T in cliques if len(T)==t}
    tops=[Q for Q in cliques if len(Q)==t+1]
    assert tops and len(targets)+len(tops)==len(cliques)
    first={T for T in targets if T[1]>=q}
    blocks=Counter((T[0]//5,T[1:]) for T in first)
    assert len(blocks)==b*q**(t-1) and set(blocks.values())=={5}
    degree,cover,packed=Counter(),Counter(),Counter()
    integral=0
    for Q in tops:
        x,y,*U=Q
        edge=4 if y-x==4 else x%5
        total=sum(a%q for a in U)
        faces=set(combinations(Q,t))
        assert faces<=targets
        top_first=faces&first
        assert len(top_first)==2 and len({(T[0]//5,T[1:]) for T in top_first})==1
        assert len(faces-first)==t-1
        degree.update(faces)
        if edge in ((0,2,4),(0,1,3))[total%2]:
            cover.update(faces)
            integral+=1
        if edge==total%q:
            packed.update(faces)
    assert set(cover)==targets
    assert all(degree[T]==(2 if T in first else q) for T in targets)
    assert integral==3*len(blocks)
    frac=Fraction(len(tops),2)
    assert frac==Fraction(5*len(blocks),2)
    assert integral-frac==Fraction(n**t,10*t**t)
    assert max(packed.values())==1 and all(packed[T]==1 for T in targets-first)
    used=len(packed)//(t+1)
    # Every large clique spends t-1 units of the second kind of target.
    assert used*(t-1)==len(targets-first)
    exact=used+len(targets-set(packed))
    assert exact==len(targets)-t*used==5*b*(q-1)*q**(t-2)
    return dict(t=t,b=b,n=n,targets=len(targets),integral_cover=integral,
                fractional_cover=str(frac),gap=str(integral-frac),both_decompositions=exact)

if __name__=='__main__':
    print(json.dumps([check(t,b) for b in range(1,4) for t in range(2,7-b)],indent=2))
